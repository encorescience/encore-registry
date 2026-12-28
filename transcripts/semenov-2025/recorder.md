# semenov-2025 · recorder · run 51788701680

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py semenov-2025; ls -la transcripts/semenov-2025 summaries | head -60; ls docs/pilot-notes | grep semenov; wc attempts/semenov-2025*.yaml claims/semenov-2025.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if 'catalystneuro' in o:
            if 'semenov' in json.dumps(o).lower() or '001048' in p+json.dumps(o): print(p,json.dumps(o,indent=1))
        else:
            for k,v in o.items(): w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
```

**Agent calls Bash**

```bash
cat claims/semenov-2025.yaml
```

**Agent calls Bash**

```bash
cat attempts/semenov-2025-06.yaml
```

**Agent calls Bash**

```bash
cd transcripts/semenov-2025 && for f in *-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (44.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/bukxet9ul.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
[... 17 more lines not kept]
```

```
<persisted-output>
Output too large (71.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/b7zr5gfyc.txt

Preview (first 2KB):
# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
# 001271 to 001274.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
# files used several ids for one finding, one of them was kept. The attempts, questions and
# transcripts made on those files were not read.
#
# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (138.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/bb6tz4dl5.txt

Preview (first 2KB):
schema_version: 3
id: semenov-2025-06
datasets:
- archive: dandi
  id: '001030'
  version: 0.240520.1924
  doi: 10.48324/dandi.001030/0.240520.1924
  relation: primary
- archive: dandi
  id: '001031'
  version: 0.240520.1924
  doi: 10.48324/dandi.001031/0.240520.1924
  relation: primary
- archive: dandi
  id: '001032'
  version: 0.240527.1432
[... 67 more lines not kept]
```

```
<persisted-output>
Output too large (45.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/bbnmici2s.txt

Preview (first 2KB):
=== author-report.md
The repeat attempt on `semenov-2025` is finished: 11 of the 44 claims reproduced, 10 partially reproduced, 14 not reproduced and 9 blocked. The entry passes its checks with 0 errors, the notebook runs cleanly, and the handover is built. I did not verify my own work, and I saw no earlier attempt's results.

The paper's main finding holds. Unmodulated 2- and 20-kHz sine waves excite the neurons, stronger waves act sooner and give more APs, modulated waves give fewer APs, and tetrodotoxin (TTX) abolishes both the APs and the sustained depolarization. Many absolute values do not match.

## 1. Outcomes

An asterisk marks an outcome that rests on a recorded assumption.

| Claim | Outcome | Key numbers |
|---|---|---|
| ap-amplitude-duration | partial* | peak 10.0 to 11.0% (paper 11.3); duration 4 to 5 or 20 to 23 ms depending on measure (paper 8) |
| fig1-pure-sine-excites-all | not reproduced* | 28/29 neurons at 2 kHz, 15/17 at 20 kHz (90% needed) |
| fig1-onset-delay | not reproduced | median 62 ms (range asked 90 to 220) |
| fig1-max-rate-ceiling | not reproduced* | 39 Hz (paper 60 to 90) |
| fig1-more-and-longer-aps | reproduced | count rises in 36/36, duration in 24/36 |
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/bukxet9ul.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	=== docs/pilot-notes/adams-2017-01.md
7	# adams-2017, Adams et al. 2017
8	
9	Three claims reproduced on the dataset and seven not reproduced; the four
10	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
11	`with_inputs`) are counted apart, with one reproduced and three not
12	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
13	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
14	`table3-analysis-subset`, that a PD participant with an empty Impact field
15	counts as Mild, and `individual-features-unreliable` and
16	`under-400-words-sufficient`, on the readings and cleaning used where the
17	criterion fixes only the evaluation scheme. The first verification round
18	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
19	the record had not reproduced; the author took it. The second round agreed
20	with all 15, and nothing was proposed after it, so there was no third round.
[... 641 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a1a58658-229a-4140-b1ed-6e79daa3b7a2/tool-results/bbnmici2s.txt"
}
```

```
1	=== author-report.md
2	The repeat attempt on `semenov-2025` is finished: 11 of the 44 claims reproduced, 10 partially reproduced, 14 not reproduced and 9 blocked. The entry passes its checks with 0 errors, the notebook runs cleanly, and the handover is built. I did not verify my own work, and I saw no earlier attempt's results.
3	
4	The paper's main finding holds. Unmodulated 2- and 20-kHz sine waves excite the neurons, stronger waves act sooner and give more APs, modulated waves give fewer APs, and tetrodotoxin (TTX) abolishes both the APs and the sustained depolarization. Many absolute values do not match.
5	
6	## 1. Outcomes
7	
8	An asterisk marks an outcome that rests on a recorded assumption.
9	
10	| Claim | Outcome | Key numbers |
11	|---|---|---|
12	| ap-amplitude-duration | partial* | peak 10.0 to 11.0% (paper 11.3); duration 4 to 5 or 20 to 23 ms depending on measure (paper 8) |
13	| fig1-pure-sine-excites-all | not reproduced* | 28/29 neurons at 2 kHz, 15/17 at 20 kHz (90% needed) |
14	| fig1-onset-delay | not reproduced | median 62 ms (range asked 90 to 220) |
15	| fig1-max-rate-ceiling | not reproduced* | 39 Hz (paper 60 to 90) |
16	| fig1-more-and-longer-aps | reproduced | count rises in 36/36, duration in 24/36 |
17	| fig1-excitation-block | partial* | 3 of 7 neurons |
18	| fig1-20khz-needs-twice-the-field | not reproduced* | ratios 2.07, 2.40, 3.19, 2.97 (paper about 2) |
19	| fig2d-5ap-above-1ap | not reproduced* | fails for unmodulated 2 kHz only (93 vs 94 V/cm) |
20	| fig2d-modulated-thresholds-higher | partial* | significant for 20 kHz, 5 APs only |
[... 489 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/semenov-2025.yaml",
 "allow_large": true
}
```

```
1	# Claims for Semenov, Kim, Silkuniene & Pakhomov (2025), "Excitation and polarization of isolated
2	# neurons by high-frequency sine waves for temporal interference stimulation", Cell Reports Physical
3	# Science 6, 102660, doi:10.1016/j.xcrp.2025.102660, tested on DANDI:001030 to 001035, 001048 and
4	# 001271 to 001274.
5	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
6	# protocol as stated in docs/protocol.md (pilot-20). It replaces five files, one per dataset, read on
7	# 2026-10-22 (claims/semenov-2025/). Their ids are kept where the finding is the same; where those
8	# files used several ids for one finding, one of them was kept. The attempts, questions and
9	# transcripts made on those files were not read.
10	#
11	# TEXT READ. The NIH author manuscript (NIHMS2098259, PMC12320893) as served by Europe PMC, with main
12	# text, figure legends and Methods, and the supplement (Figures S1 to S4 and Table S1), all in
13	# paper/10.1016-j.xcrp.2025.102660.txt. The version of record was not read. The pages of Figures S1 to
14	# S4 were looked at in the supplement PDF. There is no PDF of the main text, so the images of Figures 1
15	# to 6 were not seen, and values given only in them are not used (the bars and n of Figure 2D, the
16	# points of Figure 3B, the group means of Figures 4D and 4E, the ROI positions of Figure 5E). The text
17	# has no paragraph breaks, so sources name the section and the figure, and the place where needed.
18	#
19	# CODE. The paper says "This paper does not report original code" and links none, so nothing below is
20	# settled by code. Software named in it are Fiji ImageJ 1.53C or MetaMorph 7.7 (emission), Grapher 16
[... 1006 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/semenov-2025-06.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: semenov-2025-06
3	datasets:
4	- archive: dandi
5	  id: '001030'
6	  version: 0.240520.1924
7	  doi: 10.48324/dandi.001030/0.240520.1924
8	  relation: primary
9	- archive: dandi
10	  id: '001031'
11	  version: 0.240520.1924
12	  doi: 10.48324/dandi.001031/0.240520.1924
13	  relation: primary
14	- archive: dandi
15	  id: '001032'
16	  version: 0.240527.1432
17	  doi: 10.48324/dandi.001032/0.240527.1432
18	  relation: primary
19	- archive: dandi
20	  id: '001033'
[... 2234 more lines not kept]
```

**Agent calls Bash**

```bash
cd  && python - <<'E'
import json,yaml,collections
d=json.load(open('targets/dandisets.json'))
ids="001030 001031 001032 001033 001034 001035 001048 001271 001272 001273 001274".split()
def w(o):
    if isinstance(o,dict):
        if o.get('dandiset') in ids: print(o['dandiset'],o['name'],o.get('catalystneuro'))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
a=yaml.safe_load(open('attempts/semenov-2025-06.yaml'))
print(collections.Counter((o['outcome'],o.get('blocked_by')) for o in a['outcomes']), sum(bool(o.get('assumed')) for o in a['outcomes']))
print(len(a['findings']),collections.Counter(f.get('severity') for f in a['findings']))
E
cd docs/pilot-notes; grep -m1 '^# ' *-0[2-9].md | grep -v 'semenov-2026' | head -40; cat ../../summaries/README.md ../../summaries/a{dams-2017,llen-2026,lonso-2020}-01.md
```

```
001030 High-frequency (2 kHz) sine wave  stimulation of individual hippocampal neurons: the effect of electric field []
001031 High-frequency (100 kHz) rectangular bipolar pulses stimulation of individual hippocampal neurons: the effect of electric field []
001032 Characterization of Neuron Action Potential Triggering Using Sine Wave Electrostimulation at Varying Frequencies_part1 []
001033 Characterization of Neuron Action Potential Triggering Using Sine Wave Electrostimulation at Varying Frequencies_part2 []
001034 Characterization of Neuron Action Potential Triggering Using Sine Wave Electrostimulation at Varying Frequencies_part3 []
001035 Characterization of Neuron Action Potential Triggering Using Sine Wave Electrostimulation at Varying Frequencies_part4 []
001048 Plasma membrane conductance changes in response to supraphysiological hyperpolarization []
001271 Tetrodotoxin Blockade of Sodium Channels Abolishes Action Potential Formation During Intense Sinewave Stimulation []
001272 The Use of Di8-ANEPPS to Evaluate Neuronal Sensitivity to Unmodulated Sine Waves []
001273 Kinetics of Membrane Charging and Its Dependence on Neuron Shape and Alignment with the Electric Field []
001274 Characterization of Plasma Membrane Polarization in Hippocampal Neurons During Sine Wave and Modulated Sine Wave Stimulation []
Counter({('not_reproduced', None): 15, ('reproduced', None): 11, ('partially_reproduced', None): 10, ('blocked', 'metadata_insufficient'): 6, ('blocked', 'data_missing'): 1, ('blocked', 'other'): 1}) 26
31 Counter({'major': 11, 'minor': 10, None: 8, 'critical': 2})
amjad-2025-02.md:# amjad-2025, Amjad et al. 2025, second attempt
arbabi-2023-02.md:# arbabi-2023, Arbabi et al. 2023, second attempt
asari-2009-02.md:# asari-2009, Asari et al. 2009, second attempt
bakker-2025-02.md:# bakker-2025, Bakker et al. 2025, second attempt
barzo-2025-02.md:# barzo-2025, Barzo et al. 2025, second attempt
boran-2022-02.md:# boran-2022, Boran et al. 2022, again (blind repea
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
cat > docs/pilot-notes/semenov-2025-06.md <<'E'
# semenov-2025, Semenov et al. 2025, sixth attempt

Eleven claims reproduced on the dataset, ten partially, 15 not reproduced and
eight blocked, six for insufficient metadata, one for missing data and one,
`fig3-not-heating`, as `other`, since no neuron was tested at 63 V/cm in both
solutions. Twenty-six outcomes rest on an assumption, among them the reading of
AP peaks on a 1-ms running mean, the use of neurons with a session just below
threshold only, the volts taken as delivered and the camera's level without
light left in the emission. The first verification round agreed with 43 of the
44 outcomes and gave `fig3-extrapolated-threshold` as not reproduced where the
record had blocked; the author took it. The second round agreed with all 44, and
nothing was proposed after it, so there was no third round. This attempt uses
all eleven dandisets of the paper with one claims file, written again from the
paper to replace five files, one per dataset. Against `semenov-2025-05` ten
outcomes differ, all because the claims changed: seven were blocked before for
want of ROIs, which the new file has rebuilt from the images, and three have new
criteria. All 14 earlier findings are still present, one of them added to this
record only on prompt. The attempt is recorded as not blind: in its second
revision run the author printed the summary of `semenov-2025-05`, which
`tools/blind.sh` does not hide, after the outcomes had been set and verified, and
that run changed none. The paper, Semenov, Kim, Silkuniene and Pakhomov,
"Excitation and polarization of isolated neurons by high-frequency sine waves
for temporal interference stimulation" (Cell Reports Physical Science 6,
102660), images the optical membrane potential of cultured rat hippocampal
neurons and reports that unmodulated 2- and 20-kHz sine waves excite every
neuron, at thresholds similar to or lower than those of waves modulated at 20 Hz,
that lower conductivity halves the thresholds, that tetrodotoxin (TTX) blocks
both APs and sustained depolarization, and that sine waves polarize the membrane
less than 2-us pulses. The claims were written from the NIH author manuscript and
the supplement, without the images of Figures 1 to 6; the paper links no code,
and 12 details are left open (O1 to O12). The halving with conductivity, the
effect of cell orientation on charging and the claims on the cells of Figures 5
and S3 could not be tested. Unmodulated waves gave more APs than modulated ones
in 47 of 49 pairs, AP number rose with field in 36 of 36 cases, and TTX left 0 of
278 APs and no sustained depolarization at any of 9 fields. At 2 kHz 28 of 29
neurons fired, but at 20 kHz 15 of 17 did (88%, against the 90% asked). The 2-kHz
threshold is 93.6 V/cm with bracketed neurons and 75.5 with every neuron, against
57.7 ± 3.6; it would match if 58 to 65% or 72 to 81% of the stated amplitude was
delivered. The 20-kHz thresholds are 2.07 to 3.19 times the 2-kHz ones, against
about 2, the median onset delay is 61.6 ms against 100 to 200, and the median
rate ceiling is 39.1 Hz against 60 to 90, or 59 to 62 Hz under the other AP rule.
Modulated thresholds are significantly higher for 20 kHz and 5 APs only, on two
modulated neurons, and 97% of 112 APs fall near a beat's peak. In the strobe data
the sine sensitivity is below the pulse sensitivity in all 18 ROIs, at 38% of it
(the paper 42%), but the pulse value is 13.7% per kV/cm against 28 ± 2.5; with
the camera's level subtracted, which the paper does not mention, it is 25.8 and
`fig6b-pulse-sensitivity`, `fig6c-sine-sensitivity` and `fig4-no-pole-difference`
would reproduce under the adopted readings, 6B in 1 of 4 readings and 6C in 3 of
24. None of the four pooled time constants is within the paper's error. Round 1
found that stated volts were used as the delivered field, that the camera's level
was left in F0, that bracketed thresholds leave groups of one and two neurons and
that using the whole 16 x 16 frame as the soma departs from the claims file; in
reply the shares of the voltage that would match were tabulated, every strobe
reading was run with and without the level, and the departure was declared.
Round 2 found a missing assumption flag, an incomplete table of outcomes that
hang on one choice and nine sentences the outputs did not support, which were
corrected, and doubted part of a critical finding, on neuron 5_1, which the
author withdrew after looking at the images. No question went to a reader. The
author's session ran from 08:38 to 10:14 UTC; the first full run stopped on a
cell-order error, and the images without a laser flash were found late, after
which all strobe results were recomputed. The notebook ran in 329 s at first and
453 s after the second revision.

001034, part 3 of the series, is a copy of 001032, part 1: all 178 recordings
have identical pixel values, start times and stimuli under other subject names,
so pooling the parts counts 14 neurons twice, and the recordings its title
announces are not in it (critical). In 001032, and so in its copy, the nine
20-kHz sessions of 13_1 from 23:34 on and the first session of 14_1 show one cell
(image correlation 0.99) that matches neither neuron's other sessions (critical).
The volts in 001032 to 001035 are not the delivered amplitude, which the files say
was somewhat smaller by frequency-dependent factors they do not give, so the
fields are upper bounds, and 001271 and 001272 do not say whether volts are
peak-to-peak (major). There are no 250-ms sessions in sodium gluconate, so the
experiments of Figures 3A and 3B are missing, and 001272 holds three Di-8-ANEPPS
neurons where the paper reports eight (major). 001273 and 001274 hold no ROIs, no
shape or orientation labels and nothing that names the cells of Figures 5 and S3,
and the pulse polarity is never given (major). Among the 245 strobe recordings
read, the first image was taken without a laser flash in 194 and 97 other images
were too, none of them marked (major). 001274 has three to five recordings of each
wave per cell, where the Figure 5 legend averages 12 sessions (major). The text of
every TTX session (71 in 001271, 112 in 001274) says TTX "caused sustained
depolarization", which the data show in none of the 71, and in 001271 the change
to vehicle is not marked (major). Seven 20-kHz sessions of 12_4 in 001035 show no
cell (major); this finding came in the last revision and no verifier has reviewed
it. 001030 and 001031 name C57BL/6 mice where the paper used Sprague-Dawley rats,
and make each combination of neuron and voltage a subject (major). Among the minor
findings, the first frame of every movie is 2 to 4 times brighter than the next,
the movies are 16 x 16 pixels where the Methods give 64 x 64, the electrode gap is
140 um against 120, half the recordings of 001273 store their images in backward
order, 001273 has 17 experiments against 19, 112 of the 136 recordings of the last
series of 001274 were made in TTX, and 001048, calcium imaging of HEK cells, names
this paper but is not in its list. In the paper, the parallel and perpendicular
cells are compared with a paired test in the Results and an unpaired one in the
legend of Figure 4, and the temperature rises follow from neither the peak nor the
RMS field. Six questions are put to the paper's authors: how APs were detected and
their duration measured, whether the camera's level was subtracted, which neurons
and AP count give 57.7 V/cm and whether the field was set or measured, the ROI
size, debris region and fit settings, how sustained depolarization was judged, and
which dataset and recordings belong to which figure.

The author's points on the protocol: the claims file asks for an Otsu outline of
the soma, but the stored movies are already cropped to it, and the whole frame was
used; the AP rule does not say how to read peaks from noise, and taken literally
it finds APs in 35% of the sessions with TTX or no stimulus; it is not said
whether a variant outside the criterion that changes the outcome makes it
`assumed`; cells C7 and C8 are blocked without labels although one cell behaves
like C7, since choosing it by its behaviour would be circular;
`figs1-eight-neurons` tests what was deposited and not the paper; `measured` takes
one number per expected value where some values cover several groups; finding
cells that can be copied and run would each have to reload the data, and they
reuse what the notebook has loaded; and no rule covers a dataset that is listed
for the paper but is not its data (001048), which was pinned and recorded as a
finding.
E
cat > summaries/semenov-2025-06.md <<'E'
In this data, unmodulated kilohertz sine waves excited most neurons and evoked more action potentials than waves modulated at 20 Hz, and tetrodotoxin abolished both firing and sustained depolarization, as reported. The excitation threshold at 2 kHz did not reproduce (93.6 V/cm against 57.7), and the files say the delivered field was lower than stated by an unspecified factor. Sine waves polarized the membrane less than brief pulses, but the absolute sensitivity to pulses was too low, probably because the paper does not say whether the camera's dark level was subtracted. The reported membrane charging times were not matched with regions rebuilt from the images. Whether low conductivity halves thresholds, or cell orientation slows charging, could not be tested because recordings and labels are missing.
E
wc -w summaries/semenov-2025-06.md; grep -nE '—|–|rather|\*\*' docs/pilot-notes/semenov-2025-06.md summaries/semenov-2025-06.md; awk 'length>84' docs/pilot-notes/semenov-2025-06.md; git status --short
```

```
125 summaries/semenov-2025-06.md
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
?? docs/pilot-notes/semenov-2025-06.md
?? scripts
?? summaries/semenov-2025-06.md
```

**Agent calls Bash**

```bash
cat > summaries/semenov-2025-06.md <<'E'
In this data, unmodulated kilohertz sine waves excited most neurons, not all as reported, and evoked more action potentials than waves modulated at 20 Hz; tetrodotoxin abolished both firing and sustained depolarization. The 2-kHz excitation threshold did not reproduce (93.6 V/cm against 57.7), and the files say the delivered field was lower than stated by an unspecified factor. Sine waves polarized the membrane less than brief pulses, but sensitivity to pulses was too low, probably because the paper does not mention whether the camera's dark level was subtracted. Membrane charging times did not match in regions rebuilt from the images. Whether low conductivity halves thresholds, or cell orientation slows charging, could not be tested because recordings and labels are missing.
E
sed -i 's/^all eleven dandisets of the paper with one claims file, written again from the$/all eleven dandisets with one claims file, written again from the/' docs/pilot-notes/semenov-2025-06.md
wc -w summaries/semenov-2025-06.md; grep -n 'eleven dandisets' docs/pilot-notes/semenov-2025-06.md; git status --short docs summaries attempts claims entries
```

```
120 summaries/semenov-2025-06.md
13:all eleven dandisets with one claims file, written again from the
?? docs/pilot-notes/semenov-2025-06.md
?? summaries/semenov-2025-06.md
```

**Agent calls Bash**

```bash
sed -i 's/ Membrane charging times did not match in regions rebuilt from the images\./ Charging times did not match in regions rebuilt from the images./; s/does not mention whether the camera.s dark level was subtracted/mentions no subtraction of the camera'"'"'s dark level/' summaries/semenov-2025-06.md
wc -w summaries/semenov-2025-06.md; cat summaries/semenov-2025-06.md docs/pilot-notes/semenov-2025-06.md
```

```
117 summaries/semenov-2025-06.md
In this data, unmodulated kilohertz sine waves excited most neurons, not all as reported, and evoked more action potentials than waves modulated at 20 Hz; tetrodotoxin abolished both firing and sustained depolarization. The 2-kHz excitation threshold did not reproduce (93.6 V/cm against 57.7), and the files say the delivered field was lower than stated by an unspecified factor. Sine waves polarized the membrane less than brief pulses, but sensitivity to pulses was too low, probably because the paper mentions no subtraction of the camera's dark level. Charging times did not match in regions rebuilt from the images. Whether low conductivity halves thresholds, or cell orientation slows charging, could not be tested because recordings and labels are missing.
# semenov-2025, Semenov et al. 2025, sixth attempt

Eleven claims reproduced on the dataset, ten partially, 15 not reproduced and
eight blocked, six for insufficient metadata, one for missing data and one,
`fig3-not-heating`, as `other`, since no neuron was tested at 63 V/cm in both
solutions. Twenty-six outcomes rest on an assumption, among them the reading of
AP peaks on a 1-ms running mean, the use of neurons with a session just below
threshold only, the volts taken as delivered and the camera's level without
light left in the emission. The first verification round agreed with 43 of the
44 outcomes and gave `fig3-extrapolated-threshold` as not reproduced where the
record had blocked; the author took it. The second round agreed with all 44, and
nothing was proposed after it, so there was no third round. This attempt uses
all eleven dandisets with one claims file, written again from the
paper to replace five files, one per dataset. Against `semenov-2025-05` ten
outcomes differ, all because the claims changed: seven were blocked before for
want of ROIs, which the new file has rebuilt from the images, and three have new
criteria. All 14 earlier findings are still present, one of them 
[... 96 more lines not kept]
```

**Agent**

# semenov-2025, Semenov et al. 2025, sixth attempt

Eleven claims reproduced on the dataset, ten partially, 15 not reproduced and
eight blocked, six for insufficient metadata, one for missing data and one,
`fig3-not-heating`, as `other`, since no neuron was tested at 63 V/cm in both
solutions. Twenty-six outcomes rest on an assumption, among them the reading of
AP peaks on a 1-ms running mean, the use of neurons with a session just below
threshold only, the volts taken as delivered and the camera's level without
light left in the emission. The first verification round agreed with 43 of the
44 outcomes and gave `fig3-extrapolated-threshold` as not reproduced where the
record had blocked; the author took it. The second round agreed with all 44, and
nothing was proposed after it, so there was no third round. This attempt uses
all eleven dandisets with one claims file, written again from the
paper to replace five files, one per dataset. Against `semenov-2025-05` ten
outcomes differ, all because the claims changed: seven were blocked before for
want of ROIs, which the new file has rebuilt from the images, and three have new
criteria. All 14 earlier findings are still present, one of them added to this
record only on prompt. The attempt is recorded as not blind: in its second
revision run the author printed the summary of `semenov-2025-05`, which
`tools/blind.sh` does not hide, after the outcomes had been set and verified, and
that run changed none. The paper, Semenov, Kim, Silkuniene and Pakhomov,
"Excitation and polarization of isolated neurons by high-frequency sine waves
for temporal interference stimulation" (Cell Reports Physical Science 6,
102660), images the optical membrane potential of cultured rat hippocampal
neurons and reports that unmodulated 2- and 20-kHz sine waves excite every
neuron, at thresholds similar to or lower than those of waves modulated at 20 Hz,
that lower conductivity halves the thresholds, that tetrodotoxin (TTX) blocks
both APs and sustained depolarization, and that sine waves polarize the membrane
less than 2-us pulses. The claims were written from the NIH author manuscript and
the supplement, without the images of Figures 1 to 6; the paper links no code,
and 12 details are left open (O1 to O12). The halving with conductivity, the
effect of cell orientation on charging and the claims on the cells of Figures 5
and S3 could not be tested. Unmodulated waves gave more APs than modulated ones
in 47 of 49 pairs, AP number rose with field in 36 of 36 cases, and TTX left 0 of
278 APs and no sustained depolarization at any of 9 fields. At 2 kHz 28 of 29
neurons fired, but at 20 kHz 15 of 17 did (88%, against the 90% asked). The 2-kHz
threshold is 93.6 V/cm with bracketed neurons and 75.5 with every neuron, against
57.7 ± 3.6; it would match if 58 to 65% or 72 to 81% of the stated amplitude was
delivered. The 20-kHz thresholds are 2.07 to 3.19 times the 2-kHz ones, against
about 2, the median onset delay is 61.6 ms against 100 to 200, and the median
rate ceiling is 39.1 Hz against 60 to 90, or 59 to 62 Hz under the other AP rule.
Modulated thresholds are significantly higher for 20 kHz and 5 APs only, on two
modulated neurons, and 97% of 112 APs fall near a beat's peak. In the strobe data
the sine sensitivity is below the pulse sensitivity in all 18 ROIs, at 38% of it
(the paper 42%), but the pulse value is 13.7% per kV/cm against 28 ± 2.5; with
the camera's level subtracted, which the paper does not mention, it is 25.8 and
`fig6b-pulse-sensitivity`, `fig6c-sine-sensitivity` and `fig4-no-pole-difference`
would reproduce under the adopted readings, 6B in 1 of 4 readings and 6C in 3 of
24. None of the four pooled time constants is within the paper's error. Round 1
found that stated volts were used as the delivered field, that the camera's level
was left in F0, that bracketed thresholds leave groups of one and two neurons and
that using the whole 16 x 16 frame as the soma departs from the claims file; in
reply the shares of the voltage that would match were tabulated, every strobe
reading was run with and without the level, and the departure was declared.
Round 2 found a missing assumption flag, an incomplete table of outcomes that
hang on one choice and nine sentences the outputs did not support, which were
corrected, and doubted part of a critical finding, on neuron 5_1, which the
author withdrew after looking at the images. No question went to a reader. The
author's session ran from 08:38 to 10:14 UTC; the first full run stopped on a
cell-order error, and the images without a laser flash were found late, after
which all strobe results were recomputed. The notebook ran in 329 s at first and
453 s after the second revision.

001034, part 3 of the series, is a copy of 001032, part 1: all 178 recordings
have identical pixel values, start times and stimuli under other subject names,
so pooling the parts counts 14 neurons twice, and the recordings its title
announces are not in it (critical). In 001032, and so in its copy, the nine
20-kHz sessions of 13_1 from 23:34 on and the first session of 14_1 show one cell
(image correlation 0.99) that matches neither neuron's other sessions (critical).
The volts in 001032 to 001035 are not the delivered amplitude, which the files say
was somewhat smaller by frequency-dependent factors they do not give, so the
fields are upper bounds, and 001271 and 001272 do not say whether volts are
peak-to-peak (major). There are no 250-ms sessions in sodium gluconate, so the
experiments of Figures 3A and 3B are missing, and 001272 holds three Di-8-ANEPPS
neurons where the paper reports eight (major). 001273 and 001274 hold no ROIs, no
shape or orientation labels and nothing that names the cells of Figures 5 and S3,
and the pulse polarity is never given (major). Among the 245 strobe recordings
read, the first image was taken without a laser flash in 194 and 97 other images
were too, none of them marked (major). 001274 has three to five recordings of each
wave per cell, where the Figure 5 legend averages 12 sessions (major). The text of
every TTX session (71 in 001271, 112 in 001274) says TTX "caused sustained
depolarization", which the data show in none of the 71, and in 001271 the change
to vehicle is not marked (major). Seven 20-kHz sessions of 12_4 in 001035 show no
cell (major); this finding came in the last revision and no verifier has reviewed
it. 001030 and 001031 name C57BL/6 mice where the paper used Sprague-Dawley rats,
and make each combination of neuron and voltage a subject (major). Among the minor
findings, the first frame of every movie is 2 to 4 times brighter than the next,
the movies are 16 x 16 pixels where the Methods give 64 x 64, the electrode gap is
140 um against 120, half the recordings of 001273 store their images in backward
order, 001273 has 17 experiments against 19, 112 of the 136 recordings of the last
series of 001274 were made in TTX, and 001048, calcium imaging of HEK cells, names
this paper but is not in its list. In the paper, the parallel and perpendicular
cells are compared with a paired test in the Results and an unpaired one in the
legend of Figure 4, and the temperature rises follow from neither the peak nor the
RMS field. Six questions are put to the paper's authors: how APs were detected and
their duration measured, whether the camera's level was subtracted, which neurons
and AP count give 57.7 V/cm and whether the field was set or measured, the ROI
size, debris region and fit settings, how sustained depolarization was judged, and
which dataset and recordings belong to which figure.

The author's points on the protocol: the claims file asks for an Otsu outline of
the soma, but the stored movies are already cropped to it, and the whole frame was
used; the AP rule does not say how to read peaks from noise, and taken literally
it finds APs in 35% of the sessions with TTX or no stimulus; it is not said
whether a variant outside the criterion that changes the outcome makes it
`assumed`; cells C7 and C8 are blocked without labels although one cell behaves
like C7, since choosing it by its behaviour would be circular;
`figs1-eight-neurons` tests what was deposited and not the paper; `measured` takes
one number per expected value where some values cover several groups; finding
cells that can be copied and run would each have to reload the data, and they
reuse what the notebook has loaded; and no rule covers a dataset that is listed
for the paper but is not its data (001048), which was pinned and recorded as a
finding.

---

In this data, unmodulated kilohertz sine waves excited most neurons, not all as reported, and evoked more action potentials than waves modulated at 20 Hz; tetrodotoxin abolished both firing and sustained depolarization. The 2-kHz excitation threshold did not reproduce (93.6 V/cm against 57.7), and the files say the delivered field was lower than stated by an unspecified factor. Sine waves polarized the membrane less than brief pulses, but sensitivity to pulses was too low, probably because the paper mentions no subtraction of the camera's dark level. Charging times did not match in regions rebuilt from the images. Whether low conductivity halves thresholds, or cell orientation slows charging, could not be tested because recordings and labels are missing.

## End of run

13 turns, 2 minutes, $1.62 at API prices, result: success.
