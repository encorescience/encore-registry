# polonenko-2024 · recorder · run 52621593261

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "== $f"; cat $f; done; python tools/readme_row.py polonenko-2024; ls -la transcripts/polonenko-2024 summaries | head -60; ls attempts claims | grep polon; grep -n -B5 -A40 ds005340 targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat attempts/polonenko-2024-01.yaml
```

**Agent calls Bash**

```bash
cat claims/polonenko-2024.yaml
```

**Agent calls Bash**

```bash
cat transcripts/polonenko-2024/*report.md
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results/bgu2vzy4t.txt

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
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results/bfa3jtqdq.txt

Preview (first 2KB):
The attempt is finished. Of the 23 claims, 17 are reproduced, 4 partially reproduced and 2 blocked. The clean run passed, `entry.py check` reports 0 errors, and the handover is built. Nothing is committed. The record is `attempts/polonenko-2024-01.yaml` and the entry is `entries/polonenko-2024/`.

## 1. Outcomes

"Order" below means the order in which the EEG is filtered: the Methods and the paper's code differ (section 2). Outcomes follow the Methods.

| Claim | Outcome | Main result (paper in brackets) |
|---|---|---|
| fig1b-natural-ratio | reproduced | 1.79 (1.80) |
| fig1b-natural-male-earlier | reproduced | 0.46 ms earlier |
| fig1b-ratio-as-in-previous-work | blocked, `dataset_missing` | 2021 recordings are on Dryad and need an account token |
| fig3a-correlation-male-female | reproduced | 0.94, 0.92, 0.88 (0.89, 0.89, 0.80) |
| fig3a-correlation-split-half | partially reproduced | test pattern holds; 183 Hz median 0.94 (0.83) |
| matched-f0-reduces-talker-difference | reproduced | 67 to 95% of the amplitude difference removed |
| fig3b-male-larger | reproduced | 12.0 nV (16.3 ± 5.1) |
| fig3b-male-earlier | reproduced | -0.145 ms (-0.17 ± 0.03) |
[... 12 more lines not kept]
```

```
<persisted-output>
Output too large (41.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results/be1hietgr.txt

Preview (first 2KB):
# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
#
# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
# Results print the models' estimates, standard errors and p-values for every effect claimed except
# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
# have no expected value). The Methods give the models and the paper's code runs them.
#
[... 11 more lines not kept]
```

```
<persisted-output>
Output too large (43.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results/bg4bj9u4j.txt

Preview (first 2KB):
schema_version: 3
id: polonenko-2024-01
datasets:
- archive: openneuro
  id: ds005340
  version: 1.0.4
  doi: 10.18112/openneuro.ds005340.v1.0.4
  relation: primary
missing_datasets:
- archive: dryad
  id: 12jm63xwd
  name: EEG of Polonenko and Maddox (2021), doi:10.5061/dryad.12jm63xwd, version 106756
  why: The 11 participants of its experiment 2 are the comparison group of Figure 1(b). The files are
    public, but Dryad answers a download with 401 unless it carries an account's token, which this
    run does not have, and they were not staged.
paper: doi:10.1121/10.0034329
[... 34 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results; head -c 29000 $D/bgu2vzy4t.txt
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
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
D=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/a24b85f1-6604-4013-b647-733b1d80eaf0/tool-results; tail -c +29001 $D/bgu2vzy4t.txt
```

**Agent calls Bash**

```bash
head -c 29000 attempts/polonenko-2024-01.yaml
```

```
column, so that the README's
band order applies, is counted apart and reproduced. One outcome,
`fig4-mua-model-synchrony-needed`, rests on an assumption: that within an
iteration of the MUA model the same 90 surrogates and weights serve every
sample size. Two are marked seed sensitive. The first verification round
agreed with all 19 outcomes, as did the second; after the second the author
proposed changing `lfp-delta-exceeds-chance` from not reproduced to
reproduced, and a third round reviewed that one claim and agreed. It pins
version 0.251225.2239, the version the paper cites and the only published
one. The paper, Aksenov, Doubovikov, Serdyukova, Gascoigne, Miller,
Drobyshevsky and Linsenmeier, "Assessing chance in neuro-vascular
interactions" (NeuroImage, 2026, 121676), records tissue PO2, single units
and LFP in 43 ten-minute resting state experiments in the barrel cortex of
11 awake rabbits, tests rolling window correlations with PO2 against AAFT
surrogate experiments and a Bayesian estimate of the chance rate, and
reports that 15 of 43 experiments have a Bonferroni-correlated neuron
against about 5 by chance (p_null 0.124), that of seven LFP bands only delta
exceeds chance, that surrogates correlate in every band, that bulk activity
does not track PO2, that a model of MUA needs about 30% or 50% of units
synchronized, and that clusters of participating neurons predict PO2 better
[... 196 more lines not kept]
```

```
schema_version: 3
id: polonenko-2024-01
datasets:
- archive: openneuro
  id: ds005340
  version: 1.0.4
  doi: 10.18112/openneuro.ds005340.v1.0.4
  relation: primary
missing_datasets:
- archive: dryad
  id: 12jm63xwd
  name: EEG of Polonenko and Maddox (2021), doi:10.5061/dryad.12jm63xwd, version 106756
  why: The 11 participants of its experiment 2 are the comparison group of Figure 1(b). The files are
    public, but Dryad answers a download with 401 unless it carries an account's token, which this
    run does not have, and they were not staged.
paper: doi:10.1121/10.0034329
date: 2026-12-29
entry: polonenko-2024
provenance:
  kind: agent
[... 431 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/polonenko-2024-01.yaml
```

```
ked."
  - claim: fig3b-male-larger
    agrees: true
    outcome: reproduced
    reason: "11.97 nV, p = 0.0094, inside 11.2 to 21.4 but near the lower edge. B2 gives 14.49 (cell 28)."
    response: "Added the 15 by 9 tables of wave V amplitude and latency, and each participant's waveforms with the picks marked."
  - claim: fig3b-male-earlier
    agrees: true
    outcome: reproduced
    reason: "−0.145 ms, p = 9.8e-5, inside −0.20 to −0.14 but near the edge (cell 30)."
    response: "Added the 15 by 9 tables of wave V amplitude and latency, and each participant's waveforms with the picks marked."
  - claim: fig3b-talker-difference-largest-at-150
    agrees: true
    outcome: reproduced
    reason: "Differences are 3.0, 20.8 and 13.0 nV. The largest is at 150 Hz under all variants (cell 32). The latency difference is largest at 183 Hz, which does not decide."
    response: "Added the 15 by 9 tables of wave V amplitude and latency, and each participant's waveforms with the picks marked."
  - claim: fig3b-amplitude-falls-with-f0
    agrees: true
    outcome: reproduced
    reason: "Slopes are −0.85 (male) and −1.00 nV/Hz (female). Both readings of the test give p < 1e-8 (cell 34)."
[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 claims/polonenko-2024.yaml
```

**Agent calls Bash**

```bash
tail -c +29001 claims/polonenko-2024.yaml
```

```
# Claims for Polonenko & Maddox (2024), JASA Express Letters 4(11), 114401.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC11558516, open access JATS,
# flattened to paper/10.1121-10.0034329.txt), with main text, Methods and the legends of Figures 1
# to 4. No PDF was supplied, so no figure was seen; no value below is read off a figure.
#
# Missing. The supplement was not supplied and was not read. By the paper it holds the ABRs of each
# participant with the picked wave V peaks marked (one figure per f0), and the tables of the linear
# mixed-effects models of wave V amplitude and latency. Claims are written all the same, because the
# Results print the models' estimates, standard errors and p-values for every effect claimed except
# one: the slopes of amplitude and latency on f0, of which the Results print only the sign and
# p < 0.001 (claims fig3b-amplitude-falls-with-f0 and fig3b-latency-rises-with-f0, which therefore
# have no expected value). The Methods give the models and the paper's code runs them.
#
# Code read: github.com/polonenkolab/peaky_pitchshift at commit
# 052235eaf000754ef1899ab59ad8398b0d439568. It holds the stimulus, experiment, model and analysis
# scripts; no data, no picked peaks and no printed model output. Used below, by file name:
# analysis_eeg.py (preprocessing, ABR derivation), compile_peaks.py (automatic and hand-picked
[... 426 more lines not kept]
```

```
e grand average ABRs of Figure 3(a) (method A). The paper gives no measure of
    distinctness, and neither the paper nor its code gives latency windows for waves I and III, which
    were picked by eye. OPEN. Both readings use the grand average from 0 ms (the start of the hand
    picker's display) to 6.5 ms (the start of the code's wave V window). The readings are (a) the click
    waveform has at least two local maxima there, each followed by a trough, and each speech waveform
    has fewer; (b) the two largest peak-to-following-trough amplitudes there are both larger for
    clicks than for either narrator, which is nearest to the Discussion's "less distinct earlier
    component waves" for speech. Each is applied at each of the three rates. Reproduced when both
    hold at all three rates; when they differ, the outcome rests on an assumption and the waveforms
    are shown.
- id: click-speech-gap-smaller-than-before
  statement: With the click rate matched to the f0 of speech, click and speech ABRs are closer in size
    than in earlier work, where clicks were presented at much lower rates.
  source: Discussion, Speech ABRs are more similar to click ABRs when the mean f0 matches the mean rate,
    paragraph 1; Results, Measured ABRs to the same mean f0 or rate are similar, independent of talker,
    paragraph 2
  quote: matching the mean click rate to the mean speech f0s brought the click and speech ABRs into a
    similar amplitude range, suggesting that stimulation rate may partially account for the previously
    described click-speech ABR differences
  data: with_inputs
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/polonenko-2024/*report.md | head -c 29000; ls transcripts/polonenko-2024
```

```
The attempt is finished. Of the 23 claims, 17 are reproduced, 4 partially reproduced and 2 blocked. The clean run passed, `entry.py check` reports 0 errors, and the handover is built. Nothing is committed. The record is `attempts/polonenko-2024-01.yaml` and the entry is `entries/polonenko-2024/`.

## 1. Outcomes

"Order" below means the order in which the EEG is filtered: the Methods and the paper's code differ (section 2). Outcomes follow the Methods.

| Claim | Outcome | Main result (paper in brackets) |
|---|---|---|
| fig1b-natural-ratio | reproduced | 1.79 (1.80) |
| fig1b-natural-male-earlier | reproduced | 0.46 ms earlier |
| fig1b-ratio-as-in-previous-work | blocked, `dataset_missing` | 2021 recordings are on Dryad and need an account token |
| fig3a-correlation-male-female | reproduced | 0.94, 0.92, 0.88 (0.89, 0.89, 0.80) |
| fig3a-correlation-split-half | partially reproduced | test pattern holds; 183 Hz median 0.94 (0.83) |
| matched-f0-reduces-talker-difference | reproduced | 67 to 95% of the amplitude difference removed |
| fig3b-male-larger | reproduced | 12.0 nV (16.3 ± 5.1) |
| fig3b-male-earlier | reproduced | -0.145 ms (-0.17 ± 0.03) |
| fig3b-talker-difference-largest-at-150 | reproduced | 3, 21, 13 nV |
| fig3b-amplitude-falls-with-f0 | reproduced | p < 0.001 |
| fig3b-latency-rises-with-f0 | reproduced | p < 0.001 |
| fig3b-narrator-slopes-similar | reproduced | p = 0.41 and 0.14 |
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/polonenko-2024/*report.md | tail -c +29001
```

```
e scale (94, 95) |
| fig2-isi-distributions | reproduced | yes | Click checks and speech reading (a) hold (74) |
| fig4-model-speech-f0-trend | reproduced | yes | Holds with the one allowed tie (82) |
| fig4-model-clicks-larger-earlier | reproduced | yes | Holds at every rate (85) |
| fig4-model-click-latency-flat | reproduced | yes | Range of one sample (88) |
| fig4-model-no-talker-difference | reproduced | yes | Both readings hold (91) |

**Assumptions.** No outcome carries `assumed: true`, and none needs it. Where readings disagree (fig3a-correlation-male-female, fig3b-clicks-larger, fig2-isi-distributions), the criterion asks for only one.

**Claims file.** I found no place where it misreads the paper's text. Header A(1) is wrong about the code: it says "only the trial weights change" between the two filter orders. Cell 0 now reports this without correcting the file.

## 2. Sentences against the outputs

The numbers in the "Result" conclusions agree with the outputs apart from rounding. These sentences are not fully supported. None changes an outcome.

1. **Cell 83:** "the best point lies on edges of the paper's grid (m5 = 4.9, shift 1 = 0 and shift 5 = 0.3 ms)".
   - The list is incomplete. By the arrays in cell 79, m3 = 2.2 and shift 3 = 0.6 are also the last values of their grids, so five of six parameters are on an edge.
   - I missed this in round 1. The wider grid covers it.
2. **Cell 72:** "every speech waveform has at least three local maxima".
   - This holds for the Methods order only. In the code's order, male speech at 183 Hz has two (cell 69). The record's note has the same wording.
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "ds005340" targets | cut -c1-600 | head; python3 - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d),len(d)); 
s=d if isinstance(d,list) else list(d.items())
print(str(s[0])[:900])
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and ('005340' in v or 'olonenko' in v) for v in o.values()): print(p,json.dumps(o)[:3000])
        for k,v in o.items():
            if '005340' in k: print(p,k,json.dumps(v)[:3000])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+f'[{i}]')
w(d)
E
cat summaries/README.md; for f in abramson-2023 adams-2017 aimon-2019 aksenov-2026; do cat summaries/$f-01.md; done; grep -ln "OPENNEURO\|OpenNeuro" docs/pilot-notes/*.md | head -5; git status --short
```

```
targets/openneuro.json:8837:   "id": "ds005340",
targets/openneuro.json:8839:   "url": "https://openneuro.org/datasets/ds005340/versions/1.0.4",
targets/openneuro.json:8840:   "doi": "10.18112/openneuro.ds005340.v1.0.4",
<class 'dict'> 5
('schema_version', 1)
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
Of the paper's main findings, the correlation 
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 8830,8875p targets/openneuro.json; grep -c catalystneuro targets/openneuro.json; head -c 1500 docs/pilot-notes/hassall-2022-01.md; git status --short scripts; ls -la scripts | head -4
```

```
"pmid": "31149639",
     "pmcid": "PMC6515849"
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ds005340",
   "name": "Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech",
   "url": "https://openneuro.org/datasets/ds005340/versions/1.0.4",
   "doi": "10.18112/openneuro.ds005340.v1.0.4",
   "published_version": "1.0.4",
   "git_commit": "11e4f5d59bdfe6d14d6a4d54a7aadb3bdb47d3ae",
   "versions": 5,
   "latest": true,
   "published": "2024-11-22",
   "license": "CC0",
   "bids_version": "1.7.0",
   "modalities": [
    "eeg"
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json
d=json.load(open('targets/openneuro.json'))
for k,v in d.items():
  if isinstance(v,list):
    for e in v:
      if isinstance(e,dict) and e.get('id')=='ds005340': e.pop('layout',None); print(json.dumps(e,indent=0)[:5000])"
```

```
{
"id": "ds005340",
"name": "Fundamental frequency predominantly drives talker differences in auditory brainstem responses to continuous speech",
"url": "https://openneuro.org/datasets/ds005340/versions/1.0.4",
"doi": "10.18112/openneuro.ds005340.v1.0.4",
"published_version": "1.0.4",
"git_commit": "11e4f5d59bdfe6d14d6a4d54a7aadb3bdb47d3ae",
"versions": 5,
"latest": true,
"published": "2024-11-22",
"license": "CC0",
"bids_version": "1.7.0",
"modalities": [
"eeg"
],
"subjects": 15,
"sessions": [],
"tasks": [
"peakypitch"
],
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/polonenko-2024-01.md <<'E'
# polonenko-2024, Polonenko et al. 2024

Thirteen claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the six claims that also use outside data or
models (`with_inputs`) are counted apart, with four reproduced and two blocked,
`fig1b-ratio-as-in-previous-work` as `dataset_missing` and
`click-speech-gap-smaller-than-before` as `data_missing`. No outcome rests on an
assumption. The first verification round agreed with 22 of the 23 outcomes and
gave `fig3a-clicks-distinct-early-waves` as not reproduced where the record had
partially reproduced on an assumption; the author took it. The second round
agreed with all 23 and nothing was proposed after it, so there was no third
round. It pins version 1.0.4, where the paper cites 1.0.2; the two hold the same
data. The paper, Polonenko and Maddox, "Fundamental frequency predominantly
drives talker differences in auditory brainstem responses to continuous speech"
(JASA Express Letters 4(11), 114401), records the auditory brainstem response
(ABR) of 15 adults to clicks and to a male and a female narrator, each shifted
to mean f0 of 123, 150 and 183 Hz, and reports that matching f0 removes much of
the difference between the talkers, that wave V becomes smaller and later as f0
rises, that clicks still give a larger and earlier wave V than speech, and that
modeled ABRs show the f0 effect but neither the small talker difference nor the
click latency change. The claims were written from the version of record and the
paper's code (commit 052235e), without the figures or the supplement. The
comparison with the 2021 recordings could not be tested, as Dryad asks for an
account's token, nor could the comparison of the click-speech gap with earlier
work, as neither cited study gives click and speech amplitudes on one scale. At
natural f0 the male/female wave V ratio is 1.786 against 1.80 ± 0.14, and
matching f0 removes 67 to 95% of the amplitude difference. The remaining
difference is 12.0 nV and -0.145 ms, against 16.3 ± 5.1 nV and -0.17 ± 0.03 ms,
both near the edge of tolerance. `fig3a-correlation-split-half` is partial
because the median at 183 Hz is 0.939 against 0.83 ± 0.083; with the code's
order of filters it would be reproduced under the code's own reading.
`fig3b-clicks-earlier` is partial because clicks lead by 0.424 ms against 0.35 ±
0.03, and `fig3b-click-slopes-similar` because the latency slope difference is
-0.00135 ms/Hz against 0.003 ± 0.001; neither can be traced to a cause without
the authors' wave V picks and the supplement. `fig3a-clicks-distinct-early-waves`
fails the registry's measure of distinctness, as the paper gives none, and the
record says this is not evidence against the paper. The modeled ABRs start from
the auditory nerve output stored in the dataset, and the best fit lies on an
edge of the paper's grid in five of six parameters, though a wider grid gives
the same trends. Round 1 also found that the code's order of filters changes
more than the trial weights, that the stored nerve output had not been compared
with a fresh run and that saturation was examined in one recording only; in
reply a new run on one click and one speech trial correlated with the stored
output at 0.9999, and all 15 recordings were checked. Round 2 listed twelve
statements that the outputs did not fully support, among them that the paper's
numbers follow the code's order, which were corrected. The author asked a reader
no questions. The notebook ran in 253 s at first, streaming about 20 GB, and in
under five minutes at the end. The one attempt to install the nerve model
package `cochlea` failed in the author's run, and it was compiled for the check
after round 1.

The findings on the data are all minor. One male_high trial of sub-02 holds 1.3
s of amplifier saturation (beyond 8000 µV) that no column or annotation marks,
though weighting by inverse variance removes its effect; the other saturated
stretches of that recording and those of sub-05 (295 s), sub-13 (0.11 s) and
sub-14 (0.01 s) lie outside the trials. The click trains of the two ears are
independent, where the paper says all stimuli were played diotically, and the
123 and 183 per s trains hold 122 and 182 clicks per s in each ear. The stored
auditory nerve output (`anm`) has no unit, no description of its two rows, its
scale factor (4.2767e-14) or its 1 ms shift, which can be read only from the
paper's code. The onsets in `events.tsv` are moved by 8 samples (0.8 ms) for the
tubing delay, which the README does not quantify and the paper gives as 0.9 ms.
The sidecars of all 15 recordings give the EEG reference as FCz, where the paper
records Fz against each earlobe, and `events.json` and the README name a file
pattern and a sidecar that are not in the snapshot. The authors picked wave V by
eye, and neither the picks nor a rule for them are in the paper, its code or the
dataset; two automatic rules agree on every outcome. In the paper's code, the
raw EEG is filtered at 1 to 2000 Hz and the ABRs at 150 to 2000 Hz afterwards,
where the Methods filter the raw EEG at 150 to 2000 Hz; the code's order gives
the published Wilcoxon statistics exactly (W = 10, 28 and 44, against 12, 50 and
34), so the published correlation tests come from it. `create_model.py` cannot
produce the modeled speech ABRs as deposited, and the loop in
`analysis_plotting.py` that prints the correlation medians has its labels
exchanged, though the text of the paper is right. In the paper, p < 0.001 is
printed for a slope difference of 0.32 ± 0.21 nV/Hz, which gives p = 0.13, and
the split-half median at 183 Hz is printed as 0.83, where the analysis that
matches the paper's test statistics gives 0.863. Two questions are put to the
paper's authors: whether the picked peaks can be added to the dataset, with the
latency windows used for waves I, III and V, and by what measure waves I and III
are more distinct for clicks.

The author's points on the protocol: it does not say what to do when the data
show that the published numbers came from the code and not the Methods, and the
Methods were kept as the main result with both reported; no block reason fits
public data behind a login exactly, and `dataset_missing` was used with the
Dryad dataset listed; the early-waves criterion does not say what a part-match
is, and the general definition was used at first, with the outcome marked as
assumed; it does not cover replacing a model run with output already stored in
the dataset, which was recorded as a deviation; the local-path check flagged the
text `trial's:\n` as a Windows path, and the label was reworded; and the checker
requires `notebook` and `output` on every tested outcome, which the protocol's
field list does not mention.
E
cat > summaries/polonenko-2024-01.md <<'E'
The paper's main findings largely hold up in this data: giving a male and a female narrator the same mean pitch (f0) removed most of the difference between their auditory brainstem responses, 67 to 95% of it in wave V amplitude. Wave V became smaller and later as f0 rose, and small talker differences remained, as reported. Clicks still gave a larger and earlier wave V than speech, but their lead was longer than the paper's, for a reason that cannot be traced without the authors' hand-picked peaks. Modeled responses showed the reported f0 effect and missed the small talker difference, as in the paper. Comparisons with earlier studies could not be tested, as the older recordings or comparable amplitudes were not available.
E
wc -w summaries/polonenko-2024-01.md docs/pilot-notes/*2023-01.md docs/pilot-notes/polonenko-2024-01.md | grep -E "polon|abramson"
grep -nE "—|–|\brather\b|\*\*" summaries/polonenko-2024-01.md docs/pilot-notes/polonenko-2024-01.md; git status --short docs summaries
```

```
123 summaries/polonenko-2024-01.md
  1312 docs/pilot-notes/abramson-2023-01.md
  1157 docs/pilot-notes/polonenko-2024-01.md
?? docs/pilot-notes/polonenko-2024-01.md
?? summaries/polonenko-2024-01.md
```

**Agent calls Bash**

```bash
cat > summaries/polonenko-2024-01.md <<'E'
The paper's main findings largely hold up in this data: giving a male and a female narrator the same mean pitch (f0) removed 67 to 95% of the difference in wave V amplitude between their auditory brainstem responses. Wave V became smaller and later as f0 rose, and small talker differences remained, as reported. Clicks still gave a larger and earlier wave V than speech, but led by more than the paper reports, which cannot be explained without the authors' hand-picked peaks. Modeled responses showed the f0 effect and missed the small talker difference, as in the paper. Comparisons with earlier studies could not be tested, as the older recordings or comparable amplitudes were not available.
E
sed -i 's/^(ABR) of 15 adults to clicks and to a male and a female narrator, each shifted$/(ABR) of 15 adults to clicks and to a male and a female narrator, each heard/; s/^to mean f0 of 123, 150 and 183 Hz, and reports/at mean f0 of 123, 150 and 183 Hz, and reports/' docs/pilot-notes/polonenko-2024-01.md
wc -w summaries/polonenko-2024-01.md; sed -n 18,24p docs/pilot-notes/polonenko-2024-01.md; cat docs/pilot-notes/polonenko-2024-01.md | wc -l
```

```
116 summaries/polonenko-2024-01.md
the difference between the talkers, that wave V becomes smaller and later as f0
rises, that clicks still give a larger and earlier wave V than speech, and that
modeled ABRs show the f0 effect but neither the small talker difference nor the
click latency change. The claims were written from the version of record and the
paper's code (commit 052235e), without the figures or the supplement. The
comparison with the 2021 recordings could not be tested, as Dryad asks for an
account's token, nor could the comparison of the click-speech gap with earlier
92
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/polonenko-2024-01.md; git status --short docs summaries
```

```
# polonenko-2024, Polonenko et al. 2024

Thirteen claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the six claims that also use outside data or
models (`with_inputs`) are counted apart, with four reproduced and two blocked,
`fig1b-ratio-as-in-previous-work` as `dataset_missing` and
`click-speech-gap-smaller-than-before` as `data_missing`. No outcome rests on an
assumption. The first verification round agreed with 22 of the 23 outcomes and
gave `fig3a-clicks-distinct-early-waves` as not reproduced where the record had
partially reproduced on an assumption; the author took it. The second round
agreed with all 23 and nothing was proposed after it, so there was no third
round. It pins version 1.0.4, where the paper cites 1.0.2; the two hold the same
data. The paper, Polonenko and Maddox, "Fundamental frequency predominantly
drives talker differences in auditory brainstem responses to continuous speech"
(JASA Express Letters 4(11), 114401), records the auditory brainstem response
(ABR) of 15 adults to clicks and to a male and a female narrator, each heard
at mean f0 of 123, 150 and 183 Hz, and reports that matching f0 removes much of
the difference between the talkers, that wave V becomes smaller and later as f0
rises, that clicks still give a larger and earlier wave V than speech, and that
modeled ABRs show the f0 effect but neither the small talker difference nor the
[... 74 more lines not kept]
```

**Agent**

I wrote both files and changed nothing else; nothing is committed. `targets/dandisets.json` has no entry for ds005340. Its entry is in `targets/openneuro.json`, where `catalystneuro` is empty, so the notes leave out the conversion sentence. I took the paper's title from that entry too.

**`docs/pilot-notes/polonenko-2024-01.md`**

# polonenko-2024, Polonenko et al. 2024

Thirteen claims reproduced on the dataset, three partially and one not
reproduced, and none blocked; the six claims that also use outside data or
models (`with_inputs`) are counted apart, with four reproduced and two blocked,
`fig1b-ratio-as-in-previous-work` as `dataset_missing` and
`click-speech-gap-smaller-than-before` as `data_missing`. No outcome rests on an
assumption. The first verification round agreed with 22 of the 23 outcomes and
gave `fig3a-clicks-distinct-early-waves` as not reproduced where the record had
partially reproduced on an assumption; the author took it. The second round
agreed with all 23 and nothing was proposed after it, so there was no third
round. It pins version 1.0.4, where the paper cites 1.0.2; the two hold the same
data. The paper, Polonenko and Maddox, "Fundamental frequency predominantly
drives talker differences in auditory brainstem responses to continuous speech"
(JASA Express Letters 4(11), 114401), records the auditory brainstem response
(ABR) of 15 adults to clicks and to a male and a female narrator, each heard
at mean f0 of 123, 150 and 183 Hz, and reports that matching f0 removes much of
the difference between the talkers, that wave V becomes smaller and later as f0
rises, that clicks still give a larger and earlier wave V than speech, and that
modeled ABRs show the f0 effect but neither the small talker difference nor the
click latency change. The claims were written from the version of record and the
paper's code (commit 052235e), without the figures or the supplement. The
comparison with the 2021 recordings could not be tested, as Dryad asks for an
account's token, nor could the comparison of the click-speech gap with earlier
work, as neither cited study gives click and speech amplitudes on one scale. At
natural f0 the male/female wave V ratio is 1.786 against 1.80 ± 0.14, and
matching f0 removes 67 to 95% of the amplitude difference. The remaining
difference is 12.0 nV and -0.145 ms, against 16.3 ± 5.1 nV and -0.17 ± 0.03 ms,
both near the edge of tolerance. `fig3a-correlation-split-half` is partial
because the median at 183 Hz is 0.939 against 0.83 ± 0.083; with the code's
order of filters it would be reproduced under the code's own reading.
`fig3b-clicks-earlier` is partial because clicks lead by 0.424 ms against 0.35 ±
0.03, and `fig3b-click-slopes-similar` because the latency slope difference is
-0.00135 ms/Hz against 0.003 ± 0.001; neither can be traced to a cause without
the authors' wave V picks and the supplement. `fig3a-clicks-distinct-early-waves`
fails the registry's measure of distinctness, as the paper gives none, and the
record says this is not evidence against the paper. The modeled ABRs start from
the auditory nerve output stored in the dataset, and the best fit lies on an
edge of the paper's grid in five of six parameters, though a wider grid gives
the same trends. Round 1 also found that the code's order of filters changes
more than the trial weights, that the stored nerve output had not been compared
with a fresh run and that saturation was examined in one recording only; in
reply a new run on one click and one speech trial correlated with the stored
output at 0.9999, and all 15 recordings were checked. Round 2 listed twelve
statements that the outputs did not fully support, among them that the paper's
numbers follow the code's order, which were corrected. The author asked a reader
no questions. The notebook ran in 253 s at first, streaming about 20 GB, and in
under five minutes at the end. The one attempt to install the nerve model
package `cochlea` failed in the author's run, and it was compiled for the check
after round 1.

The findings on the data are all minor. One male_high trial of sub-02 holds 1.3
s of amplifier saturation (beyond 8000 µV) that no column or annotation marks,
though weighting by inverse variance removes its effect; the other saturated
stretches of that recording and those of sub-05 (295 s), sub-13 (0.11 s) and
sub-14 (0.01 s) lie outside the trials. The click trains of the two ears are
independent, where the paper says all stimuli were played diotically, and the
123 and 183 per s trains hold 122 and 182 clicks per s in each ear. The stored
auditory nerve output (`anm`) has no unit, no description of its two rows, its
scale factor (4.2767e-14) or its 1 ms shift, which can be read only from the
paper's code. The onsets in `events.tsv` are moved by 8 samples (0.8 ms) for the
tubing delay, which the README does not quantify and the paper gives as 0.9 ms.
The sidecars of all 15 recordings give the EEG reference as FCz, where the paper
records Fz against each earlobe, and `events.json` and the README name a file
pattern and a sidecar that are not in the snapshot. The authors picked wave V by
eye, and neither the picks nor a rule for them are in the paper, its code or the
dataset; two automatic rules agree on every outcome. In the paper's code, the
raw EEG is filtered at 1 to 2000 Hz and the ABRs at 150 to 2000 Hz afterwards,
where the Methods filter the raw EEG at 150 to 2000 Hz; the code's order gives
the published Wilcoxon statistics exactly (W = 10, 28 and 44, against 12, 50 and
34), so the published correlation tests come from it. `create_model.py` cannot
produce the modeled speech ABRs as deposited, and the loop in
`analysis_plotting.py` that prints the correlation medians has its labels
exchanged, though the text of the paper is right. In the paper, p < 0.001 is
printed for a slope difference of 0.32 ± 0.21 nV/Hz, which gives p = 0.13, and
the split-half median at 183 Hz is printed as 0.83, where the analysis that
matches the paper's test statistics gives 0.863. Two questions are put to the
paper's authors: whether the picked peaks can be added to the dataset, with the
latency windows used for waves I, III and V, and by what measure waves I and III
are more distinct for clicks.

The author's points on the protocol: it does not say what to do when the data
show that the published numbers came from the code and not the Methods, and the
Methods were kept as the main result with both reported; no block reason fits
public data behind a login exactly, and `dataset_missing` was used with the
Dryad dataset listed; the early-waves criterion does not say what a part-match
is, and the general definition was used at first, with the outcome marked as
assumed; it does not cover replacing a model run with output already stored in
the dataset, which was recorded as a deviation; the local-path check flagged the
text `trial's:\n` as a Windows path, and the label was reworded; and the checker
requires `notebook` and `output` on every tested outcome, which the protocol's
field list does not mention.

**`summaries/polonenko-2024-01.md`**

The paper's main findings largely hold up in this data: giving a male and a female narrator the same mean pitch (f0) removed 67 to 95% of the difference in wave V amplitude between their auditory brainstem responses. Wave V became smaller and later as f0 rose, and small talker differences remained, as reported. Clicks still gave a larger and earlier wave V than speech, but led by more than the paper reports, which cannot be explained without the authors' hand-picked peaks. Modeled responses showed the f0 effect and missed the small talker difference, as in the paper. Comparisons with earlier studies could not be tested, as the older recordings or comparable amplitudes were not available.

## End of run

19 turns, 1 minutes, $1.02 at API prices, result: success.
