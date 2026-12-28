# yu-2021 · recorder · run 51915070306

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py yu-2021; ls -la transcripts/yu-2021 summaries | head -60; wc attempts/yu-2021-01.yaml claims/yu-2021.yaml
```

**Agent calls Bash**

```bash
cat attempts/yu-2021-01.yaml
```

```
<persisted-output>
Output too large (40.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/b3xi80usu.txt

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
Output too large (68.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bn87xvja0.txt

Preview (first 2KB):
schema_version: 3
id: yu-2021-01
datasets:
- archive: figshare
  id: '14150336'
  version: '2'
  doi: 10.6084/m9.figshare.14150336.v2
  relation: primary
paper: doi:10.1038/s41467-021-22743-7
date: 2026-12-26
entry: yu-2021
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/yu-2021.yaml; grep -n -B5 -A40 'FIGSHARE:14150336' targets/dandisets.json
```

**Agent calls Bash**

```bash
for f in transcripts/yu-2021/*report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bob3cm5zl.txt

Preview (first 2KB):
# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
# no figure was seen, and values shown only in panels are not recorded.
# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
# Code: the paper's Code availability places its code for the normalized spike rate in the same
# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
# data, which a reader may not open, so the code was NOT read. Other code is on request only.
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (35.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bx9k90wof.txt

Preview (first 2KB):
== transcripts/yu-2021/author-report.md
The attempt on yu-2021 is written, passes the entry checks (0 errors), runs cleanly in 39 s and is handed over for verification. Nothing is committed. Of the 48 claims, 9 are reproduced, 1 partially, 3 not reproduced and 35 blocked.

## 1. Outcomes

| Claim | Outcome | Key numbers (paper's in brackets) |
|---|---|---|
| fig5ab-unit-classes | reproduced | 245 RSU, 347 FSU (same) |
| fig5a-rsu-prf-effect | reproduced | chi² 42.00 (42.02) |
| fig5a-rsu-posthoc | reproduced, assumption | all 6 listed pairs p < 0.005 |
| fig5b-fsu-no-prf-effect | reproduced | p = 0.199 (0.19) |
| fig5c-interaction | reproduced | p = 2.4e-07 (4.09e-07) |
| fig5eg-sshk-unit-classes | reproduced, assumption | 192/194 and 225/300 (same) |
| fig5e-sshk100-rsu-no-effect | reproduced | p = 0.733 (0.74) |
| fig5f-sshk100-fsu-no-effect | reproduced | p = 0.0778 (0.078) |
| fig5gh-sshk43-no-effect | partially reproduced, assumption | FSU p = 0.731; RSU p = 0.0215 |
[... 13 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/b3xi80usu.txt",
 "allow_large": true
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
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
[... 554 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bn87xvja0.txt",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: yu-2021-01
3	datasets:
4	- archive: figshare
5	  id: '14150336'
6	  version: '2'
7	  doi: 10.6084/m9.figshare.14150336.v2
8	  relation: primary
9	paper: doi:10.1038/s41467-021-22743-7
10	date: 2026-12-26
11	entry: yu-2021
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1225 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bob3cm5zl.txt",
 "allow_large": true
}
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/666bab42-eb44-4edc-be42-414315bfc814/tool-results/bx9k90wof.txt",
 "allow_large": true
}
```

```
1	# Claims for Yu, Niu, Krook-Magnuson & He (2021), "Intrinsic functional neuron-type selectivity of
2	# transcranial focused ultrasound neuromodulation", Nature Communications 12, 2519,
3	# doi:10.1038/s41467-021-22743-7, on FIGSHARE:14150336.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: paper/10.1038-s41467-021-22743-7.txt, the version of record (PubMed Central,
8	# PMC8097024, JATS XML flattened), main text, Methods, tables and legends. No PDF was supplied, so
9	# no figure was seen, and values shown only in panels are not recorded.
10	# Not read: the Supplementary Information (Supplementary Figs. 1 to 12, Table 1, Notes 1 to 3), the
11	# Source Data file, the Reporting Summary and the peer review file. None was supplied. The claims on
12	# Figures 2 to 7 rest on the main text, which carries their tests, sample sizes and Methods. The
13	# claims whose id starts with "supp" rest on sentences of the main text alone, and each says so.
14	# Code: the paper's Code availability places its code for the normalized spike rate in the same
15	# Figshare record as the data (10.6084/m9.figshare.14150336). That record is one zip file holding the
16	# data, which a reader may not open, so the code was NOT read. Other code is on request only.
17	# The quote checker does not find p = 9.3e-05 (Figure 6b, PRF 1500 against 3000 Hz), as the paper
18	# prints it "9.30 x 10-5"; confirmed by reading.
19	# The title and description of the record on Figshare (version 2) were read. They describe
20	# sorted units of 10 rats under isoflurane, five PRFs, in three conditions, tFUS at S1, SSHK 100%
[... 924 more lines not kept]
```

```
1	== transcripts/yu-2021/author-report.md
2	The attempt on yu-2021 is written, passes the entry checks (0 errors), runs cleanly in 39 s and is handed over for verification. Nothing is committed. Of the 48 claims, 9 are reproduced, 1 partially, 3 not reproduced and 35 blocked.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Key numbers (paper's in brackets) |
7	|---|---|---|
8	| fig5ab-unit-classes | reproduced | 245 RSU, 347 FSU (same) |
9	| fig5a-rsu-prf-effect | reproduced | chi² 42.00 (42.02) |
10	| fig5a-rsu-posthoc | reproduced, assumption | all 6 listed pairs p < 0.005 |
11	| fig5b-fsu-no-prf-effect | reproduced | p = 0.199 (0.19) |
12	| fig5c-interaction | reproduced | p = 2.4e-07 (4.09e-07) |
13	| fig5eg-sshk-unit-classes | reproduced, assumption | 192/194 and 225/300 (same) |
14	| fig5e-sshk100-rsu-no-effect | reproduced | p = 0.733 (0.74) |
15	| fig5f-sshk100-fsu-no-effect | reproduced | p = 0.0778 (0.078) |
16	| fig5gh-sshk43-no-effect | partially reproduced, assumption | FSU p = 0.731; RSU p = 0.0215 |
17	| supp6ad-firing-only-with-tfus | not reproduced, assumption | RSUs also rise under SSHK 100% |
18	| fig3a-mua-time-locked | not reproduced, assumption | 0 of 10 tFUS recordings rise at 1500 Hz, 1 of 10 at 3000 Hz |
19	| arf-range | not reproduced | 1.12 nN to 0.169 µN, 9.7 times below the printed range |
20	| safety-low-mi-and-heating | reproduced | mechanical index 0.112, heating below 0.003 °C |
[... 365 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B8 -A25 '14150336' targets/dandisets.json | cut -c1-600 | head -80; cat summaries/README.md; for f in adams-2017 aimon-2019 allen-2026 alonso-2020; do echo "== $f"; cat summaries/$f-01.md; done; git status --short
```

```
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
== adams-2017
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
== aimon-2019
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
== allen-2026
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay hi
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rlE '14150336|yu-2021|s41467-021-22743-7' targets docs README.md 2>/dev/null; grep -rn -A12 '14150336' targets | cut -c1-400 | head -40; ls -la scripts; git log --oneline -3 -- targets; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'));print(type(d),len(d))
x=d if isinstance(d,list) else d.get('dandisets',d)
print(list(x)[:1] if isinstance(x,(dict,list)) else '')
print(list(d)[:8])
E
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
targets/figshare.json
targets/figshare.json:733:   "id": "14150336",
targets/figshare.json-734-   "name": "Intrinsic Functional Neuron-type Selectivity of Transcranial Focused Ultrasound Neuromodulation",
targets/figshare.json:735:   "url": "https://figshare.com/articles/dataset/Intrinsic_Functional_Neuron-type_Selectivity_of_Transcranial_Focused_Ultrasound_Neuromodulation/14150336",
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 725,775p targets/figshare.json
cat > docs/pilot-notes/yu-2021-01.md <<'E'
# yu-2021, Yu et al. 2021

Nine claims reproduced on the dataset, one partially, three not reproduced and
35 blocked, all for missing data. Five outcomes rest on an assumption:
`fig5a-rsu-posthoc`, that the printed post hoc p-values are uncorrected and
judged at 0.005; `fig5eg-sshk-unit-classes`, that the spike durations were not
scaled before k-means; `fig5gh-sshk43-no-effect`, that the formula in the
deposited script's comment is the intended one; and `fig3a-mua-time-locked` and
`supp6ad-firing-only-with-tfus`, that the first 50 ms bin decides. Both
verification rounds agreed with all 48 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 2, which holds the same
file as version 1. The paper, Yu, Niu, Krook-Magnuson and He, "Intrinsic
functional neuron-type selectivity of transcranial focused ultrasound
neuromodulation" (Nature Communications 12:2519), records from rat S1 during
transcranial focused ultrasound (tFUS) at five pulse repetition frequencies
(PRF, 30 to 4500 Hz) and reports that regular-spiking units (RSUs) raise their
rate with PRF while fast-spiking units (FSUs) do not, under two anesthetics and
at a constant duty cycle, that sham stimulation, including ultrasound at the
electrode shank (SSHK), has no such effect, and that PV and CaMKII-alpha neurons
in mice prefer different PRFs. The claims were written from the main text of the
version of record; the supplement and the Source Data file were not read, as the
journal's site answered 503 and Europe PMC could not be reached. The deposit
holds only the isoflurane experiment of Figure 5, so the claims on
ketamine/xylazine (Figures 3b to 4), the constant duty cycle (Figure 6), the
mice (Figure 7), the flipped and front-of-skull shams, SSHK at 28% and 13%, the
pressure fields, the auditory cortex, the LFP, deafened animals, recovery and
histology are blocked. The tFUS claims of Figure 5 reproduce closely: 245 RSUs
and 347 FSUs, chi-squared 42.00 for the RSUs against 42.02, p = 0.199 for the
FSUs against 0.19, and an interaction of cell type and PRF at p = 2.4e-07 against
4.09e-07. At 100% SSHK neither class shows an effect (p = 0.733 and 0.0778).
These absences are fragile, as leaving out one animal brings p below 0.05 for the
tFUS FSUs and for both classes at 100% SSHK. `fig5gh-sshk43-no-effect` is
partial, with p = 0.731 for FSUs and 0.0215 for RSUs; the deposited script as
written, which adds trials of earlier units and which the paper probably used,
gives 0.382 for the RSUs and would reproduce the claim, and of 15 readings of
rate and class 7 give reproduced, 5 partially reproduced and 3 not reproduced,
so the record says the outcome should carry little weight. The two time-locking
claims are not reproduced: in the first 50 ms no tFUS recording of ten rises at
1500 Hz and one does at 3000 Hz, and over all units the RSUs rise under 100% SSHK
(108.4 against 88.1 spikes/s) and not under tFUS (60.7 against 64.2). The tFUS
response starts at 45 ms, so the `fig3a-mua-time-locked` outcome depends on the
bin, but over the whole 67 ms RSUs still rise under both, 1.494 and 1.172 times.
`arf-range` and `safety-low-mi-and-heating` are arithmetic on the paper's printed
parameters: the acoustic radiation force comes out at 1.12 nN to 0.169 uN, 9.7
times below the printed range, which Supplementary Table 1 could explain, and the
mechanical index (0.112) and heating are within the stated limits. Round 1 found
that the choice of each unit's own trials alone moves fig5gh from reproduced to
partially reproduced, that matching the deposited labels is circular, that the
absences are fragile and that the Figure 5 legend names a Bonferroni correction
the claims file omits, and asked whether other spike times had been rescaled; in
reply the time scales were checked, which gave the second critical finding below,
and the Bonferroni wording went to a reader in `questions/yu-2021.yaml`. Round 2
found sentences the outputs did not support, among them that the tFUS response
lies after the ultrasound, which rests on an assumed absolute time scale, and
these were corrected. The author's work took about 35 minutes, and the notebook
ran in 39 s at first and 133 s at the end. Two early notebook runs failed on
small bugs, both fixed.

76 of the 525 units in the SSHK_43 files are units of the SSHK_100 files of the
same animal, with every spike before onset identical and every time after onset
multiplied by 1.125; 54 are filed under a different PRF and 35 change label from
RSU to FSU, and nothing in the files says so (critical). Without them neither
class shows an effect at 43% (p = 0.14 and 0.119). In every file the spike times
before and after onset are on different time scales, with a ratio of 0.9 in all
tFUS and SSHK_100 files and 0.8 (292 units) or 0.741 (233 units) in SSHK_43,
which the README does not say (critical). A unit that does not respond then has a
normalized rate of 0.9, 0.8 or 0.741, not 1, and in SSHK_43 the scale goes with
PRF, so its rates cannot be compared across PRFs as they are; comparisons across
PRFs within tFUS and within SSHK_100 are not affected. The absolute scale is not
known, and with the first 67 ms of restored time, on an assumed scale, the
interaction of Figure 5c is gone (p = 0.331 and 0.377). The sorted units do not
look like single neurons: in 1502 of 1503 more than 1% of the intervals are below
1 ms, and the median rate before onset is 73.4 spikes/s (major). Seven pairs of
tFUS units filed under different PRFs share 20% to 38% of the smaller unit's
spikes, and two pairs of SSHK_100 units 20% and 20.9%, though leaving them out
does not change the tests of Figure 5a and 5e (major). RSU rates rise from 45 ms
under tFUS but from 5 ms under SSHK_100, and with no stimulus record the onset
cannot be checked (major). `Determine_Normalized_Spike_Rate.m` never clears its
arrays, so units are averaged with trials of earlier units, and 50 of the 592
values in `tFUS.csv` differ by more than 1%, by up to 58%, from the rate of the
unit's own trials (major). The other experiments and the spike waveforms are not
deposited (major). 15 of the 150 combinations of condition, animal and PRF have
no file, and trial counts differ within 26 of 135 recordings by more than 5,
without explanation; the README gives 2.5-2% isoflurane where the paper gives
1.5-2% (both minor). Six questions are put to the paper's authors: whether the
post hoc p-values are before or after the Bonferroni correction, whether the
durations were scaled before k-means, whether Figure 5g and 5h were computed with
the leftover trials, which measure, units and PRFs show the time-locking, whether
a parameter or the volume behind the radiation force differs in Supplementary
Table 1, and what windows were recorded and how and why the spike times were
rescaled.

The author's points on the protocol: it does not say whether the paper's code
means what it describes or what it computes when the two differ, and the
description was used with the script as written as a variant; counting each
recording once does not cover copies filed under another condition, which were
kept in the main test and left out in a variant; it is not clear whether a
journal's Source Data file counts as public elsewhere, and the claims were
blocked as `data_missing`; claims that are only arithmetic on printed parameters
have no `data` category and count towards the dataset; the severity of a derived
table that is silently wrong but does not change the group tests is not covered,
and it was rated major; it is not clear whether `assumed` still applies when the
data support one reading, and it was kept; and the two time-locking criteria
define no partial outcome, so not reproduced was used.
E
cat > summaries/yu-2021-01.md <<'E'
The paper's central finding held up in this data under isoflurane: regular-spiking units in rat S1 respond more to focused ultrasound at higher pulse repetition frequencies, while fast-spiking units do not change. The claim that firing locks to the ultrasound only when it targets the recorded neurons did not reproduce; the paper gives no measure for it, and regular-spiking units also rose with ultrasound on the electrode shank. That shank control showed no frequency effect at full power, but at 43% power the result is unreliable because 76 of 525 units are rescaled copies. The same selectivity under ketamine/xylazine and at constant duty cycle, and the cell-type preferences in mice, could not be tested because those recordings are not deposited.
E
wc -w summaries/yu-2021-01.md; grep -nE -i 'rather|—|\*\*' docs/pilot-notes/yu-2021-01.md summaries/yu-2021-01.md; awk 'length>82' docs/pilot-notes/yu-2021-01.md; git status --short docs summaries
```

```
"relation": "given",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "14150336",
   "name": "Intrinsic Functional Neuron-type Selectivity of Transcranial Focused Ultrasound Neuromodulation",
   "url": "https://figshare.com/articles/dataset/Intrinsic_Functional_Neuron-type_Selectivity_of_Transcranial_Focused_Ultrasound_Neuromodulation/14150336",
   "doi": "10.6084/m9.figshare.14150336.v2",
   "published_version": "2",
   "versions": 2,
   "item_type": "dataset",
   "published": "2021-05-10",
   "license": null,
   "asset_count": 1,
   "size_gb": 0.07,
   "data_standards": [
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
for t in json.load(open('targets/figshare.json'))['targets']:
    if t['id']=='14150336': print('catalystneuro:', t.get('catalystneuro'))
p='summaries/yu-2021-01.md'; s=open(p).read()
a="That shank control showed no frequency effect at full power, but at 43% power the result is unreliable because 76 of 525 units are rescaled copies."
b="That shank control showed no frequency effect at full power, but the 43% result is unreliable, as 76 of 525 units are rescaled copies."
assert a in s; s=s.replace(a,b); s=s.replace("could not be tested because those recordings are not deposited","could not be tested, as those recordings are not deposited")
open(p,'w').write(s); print(len(s.split())); print(s)
E
cat docs/pilot-notes/yu-2021-01.md | wc
```

```
catalystneuro: []
118
The paper's central finding held up in this data under isoflurane: regular-spiking units in rat S1 respond more to focused ultrasound at higher pulse repetition frequencies, while fast-spiking units do not change. The claim that firing locks to the ultrasound only when it targets the recorded neurons did not reproduce; the paper gives no measure for it, and regular-spiking units also rose with ultrasound on the electrode shank. That shank control showed no frequency effect at full power, but the 43% result is unreliable, as 76 of 525 units are rescaled copies. The same selectivity under ketamine/xylazine and at constant duty cycle, and the cell-type preferences in mice, could not be tested, as those recordings are not deposited.

    104    1318    7753
```

**Agent**

I wrote both files, `docs/pilot-notes/yu-2021-01.md` and `summaries/yu-2021-01.md` (118 words), and changed nothing else. Nothing is committed.

The dataset has no entry in `targets/dandisets.json`, so I used its entry in `targets/figshare.json`. Its `catalystneuro` field is empty, so the notes leave out the CatalystNeuro conversion sentence.

## Notes

# yu-2021, Yu et al. 2021

Nine claims reproduced on the dataset, one partially, three not reproduced and
35 blocked, all for missing data. Five outcomes rest on an assumption:
`fig5a-rsu-posthoc`, that the printed post hoc p-values are uncorrected and
judged at 0.005; `fig5eg-sshk-unit-classes`, that the spike durations were not
scaled before k-means; `fig5gh-sshk43-no-effect`, that the formula in the
deposited script's comment is the intended one; and `fig3a-mua-time-locked` and
`supp6ad-firing-only-with-tfus`, that the first 50 ms bin decides. Both
verification rounds agreed with all 48 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 2, which holds the same
file as version 1. The paper, Yu, Niu, Krook-Magnuson and He, "Intrinsic
functional neuron-type selectivity of transcranial focused ultrasound
neuromodulation" (Nature Communications 12:2519), records from rat S1 during
transcranial focused ultrasound (tFUS) at five pulse repetition frequencies
(PRF, 30 to 4500 Hz) and reports that regular-spiking units (RSUs) raise their
rate with PRF while fast-spiking units (FSUs) do not, under two anesthetics and
at a constant duty cycle, that sham stimulation, including ultrasound at the
electrode shank (SSHK), has no such effect, and that PV and CaMKII-alpha neurons
in mice prefer different PRFs. The claims were written from the main text of the
version of record; the supplement and the Source Data file were not read, as the
journal's site answered 503 and Europe PMC could not be reached. The deposit
holds only the isoflurane experiment of Figure 5, so the claims on
ketamine/xylazine (Figures 3b to 4), the constant duty cycle (Figure 6), the
mice (Figure 7), the flipped and front-of-skull shams, SSHK at 28% and 13%, the
pressure fields, the auditory cortex, the LFP, deafened animals, recovery and
histology are blocked. The tFUS claims of Figure 5 reproduce closely: 245 RSUs
and 347 FSUs, chi-squared 42.00 for the RSUs against 42.02, p = 0.199 for the
FSUs against 0.19, and an interaction of cell type and PRF at p = 2.4e-07 against
4.09e-07. At 100% SSHK neither class shows an effect (p = 0.733 and 0.0778).
These absences are fragile, as leaving out one animal brings p below 0.05 for the
tFUS FSUs and for both classes at 100% SSHK. `fig5gh-sshk43-no-effect` is
partial, with p = 0.731 for FSUs and 0.0215 for RSUs; the deposited script as
written, which adds trials of earlier units and which the paper probably used,
gives 0.382 for the RSUs and would reproduce the claim, and of 15 readings of
rate and class 7 give reproduced, 5 partially reproduced and 3 not reproduced,
so the record says the outcome should carry little weight. The two time-locking
claims are not reproduced: in the first 50 ms no tFUS recording of ten rises at
1500 Hz and one does at 3000 Hz, and over all units the RSUs rise under 100% SSHK
(108.4 against 88.1 spikes/s) and not under tFUS (60.7 against 64.2). The tFUS
response starts at 45 ms, so the `fig3a-mua-time-locked` outcome depends on the
bin, but over the whole 67 ms RSUs still rise under both, 1.494 and 1.172 times.
`arf-range` and `safety-low-mi-and-heating` are arithmetic on the paper's printed
parameters: the acoustic radiation force comes out at 1.12 nN to 0.169 uN, 9.7
times below the printed range, which Supplementary Table 1 could explain, and the
mechanical index (0.112) and heating are within the stated limits. Round 1 found
that the choice of each unit's own trials alone moves fig5gh from reproduced to
partially reproduced, that matching the deposited labels is circular, that the
absences are fragile and that the Figure 5 legend names a Bonferroni correction
the claims file omits, and asked whether other spike times had been rescaled; in
reply the time scales were checked, which gave the second critical finding below,
and the Bonferroni wording went to a reader in `questions/yu-2021.yaml`. Round 2
found sentences the outputs did not support, among them that the tFUS response
lies after the ultrasound, which rests on an assumed absolute time scale, and
these were corrected. The author's work took about 35 minutes, and the notebook
ran in 39 s at first and 133 s at the end. Two early notebook runs failed on
small bugs, both fixed.

76 of the 525 units in the SSHK_43 files are units of the SSHK_100 files of the
same animal, with every spike before onset identical and every time after onset
multiplied by 1.125; 54 are filed under a different PRF and 35 change label from
RSU to FSU, and nothing in the files says so (critical). Without them neither
class shows an effect at 43% (p = 0.14 and 0.119). In every file the spike times
before and after onset are on different time scales, with a ratio of 0.9 in all
tFUS and SSHK_100 files and 0.8 (292 units) or 0.741 (233 units) in SSHK_43,
which the README does not say (critical). A unit that does not respond then has a
normalized rate of 0.9, 0.8 or 0.741, not 1, and in SSHK_43 the scale goes with
PRF, so its rates cannot be compared across PRFs as they are; comparisons across
PRFs within tFUS and within SSHK_100 are not affected. The absolute scale is not
known, and with the first 67 ms of restored time, on an assumed scale, the
interaction of Figure 5c is gone (p = 0.331 and 0.377). The sorted units do not
look like single neurons: in 1502 of 1503 more than 1% of the intervals are below
1 ms, and the median rate before onset is 73.4 spikes/s (major). Seven pairs of
tFUS units filed under different PRFs share 20% to 38% of the smaller unit's
spikes, and two pairs of SSHK_100 units 20% and 20.9%, though leaving them out
does not change the tests of Figure 5a and 5e (major). RSU rates rise from 45 ms
under tFUS but from 5 ms under SSHK_100, and with no stimulus record the onset
cannot be checked (major). `Determine_Normalized_Spike_Rate.m` never clears its
arrays, so units are averaged with trials of earlier units, and 50 of the 592
values in `tFUS.csv` differ by more than 1%, by up to 58%, from the rate of the
unit's own trials (major). The other experiments and the spike waveforms are not
deposited (major). 15 of the 150 combinations of condition, animal and PRF have
no file, and trial counts differ within 26 of 135 recordings by more than 5,
without explanation; the README gives 2.5-2% isoflurane where the paper gives
1.5-2% (both minor). Six questions are put to the paper's authors: whether the
post hoc p-values are before or after the Bonferroni correction, whether the
durations were scaled before k-means, whether Figure 5g and 5h were computed with
the leftover trials, which measure, units and PRFs show the time-locking, whether
a parameter or the volume behind the radiation force differs in Supplementary
Table 1, and what windows were recorded and how and why the spike times were
rescaled.

The author's points on the protocol: it does not say whether the paper's code
means what it describes or what it computes when the two differ, and the
description was used with the script as written as a variant; counting each
recording once does not cover copies filed under another condition, which were
kept in the main test and left out in a variant; it is not clear whether a
journal's Source Data file counts as public elsewhere, and the claims were
blocked as `data_missing`; claims that are only arithmetic on printed parameters
have no `data` category and count towards the dataset; the severity of a derived
table that is silently wrong but does not change the group tests is not covered,
and it was rated major; it is not clear whether `assumed` still applies when the
data support one reading, and it was kept; and the two time-locking criteria
define no partial outcome, so not reproduced was used.

## Summary

The paper's central finding held up in this data under isoflurane: regular-spiking units in rat S1 respond more to focused ultrasound at higher pulse repetition frequencies, while fast-spiking units do not change. The claim that firing locks to the ultrasound only when it targets the recorded neurons did not reproduce; the paper gives no measure for it, and regular-spiking units also rose with ultrasound on the electrode shank. That shank control showed no frequency effect at full power, but the 43% result is unreliable, as 76 of 525 units are rescaled copies. The same selectivity under ketamine/xylazine and at constant duty cycle, and the cell-type preferences in mice, could not be tested, as those recordings are not deposited.

## End of run

13 turns, 1 minutes, $1.18 at API prices, result: success.
