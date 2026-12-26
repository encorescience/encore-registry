# payne-2023 · claims · run 51982539378

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "docs/protocol.md",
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
 "file_path": "paper/10.1063-5.0164951.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls claims/payne* ; ls docs schemas 2>/dev/null; grep -rl "SPARC:391\|payne-2023" --include=* . 2>/dev/null | head; grep -n "SPARC" docs/*.md | head -20
```

```
total 80
drwxr-xr-x  2 runner runner  4096 Dec 26 17:33 .
drwxr-xr-x 20 runner runner  4096 Dec 26 17:33 ..
-rw-r--r--  1 runner runner 72397 Dec 26 17:33 10.1063-5.0164951.txt
claims/payne-2020.yaml
docs:
agents
archives
archives.md
author-responses.md
badges.md
conversion-tracker.md
design.md
encore.md
fixing-conversions.md
outside-runs.md
paper-first.md
pilot-notes
pilot-notes.md
pipeline.md
[... 14 more lines not kept]
```

**Agent**

The supplement (supplementary Table 1) is not under `paper/`. I'll check how much rests on it, how the registry has handled that before, and what the match record says.

**Agent calls Bash**

```bash
cat papers/match/sparc-391.yaml; grep -n -A8 "payne-2023" papers/keys.yaml; ls papers/datasets | grep -i payne; head -60 claims/payne-2020.yaml; echo ----; grep -il "supplement[a-z]* .*\(not under\|not supplied\|not provided\|was not\|missing\|not available\|not read\)" claims/*.yaml | head -20; grep -ihE "^#.*supplement.*(not |missing)" claims/*.yaml | head -40; git log --oneline | head -3; ls transcripts | grep -i payne
```

```
# Whether each paper SPARC:391 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: sparc
  id: '391'
date: '2026-12-26'
papers:
- doi: 10.1063/5.0164951
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: checks
  reason: The archive says the paper describes the dataset, and the paper names no dataset.
308:  10.1063/5.0164951: payne-2023
309-  10.1063/5.0296506: hiraoka-2025
310-  10.1073/pnas.1221180110: purdon-2013
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; sed -n 1,60p tools/claims_check.py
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
[... 393 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/payne-2023.yaml; grep -h "^#" claims/chu-2014.yaml | head -20; curl -sS -m 30 https://api.pennsieve.io/discover/datasets/391 | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k in ('name','description','doi','version','tags'): print(k,':',d.get(k))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/payne-2020.yaml paper/10.1063-5.0164951.txt | head -5; grep -n "NOT READ\|not supplied" -A6 claims/*.yaml | grep -i "supplement" | head -8
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > claims/payne-2023.yaml <<'EOF'
# Claims for Payne, Osborne, Thompson, Eiber, Keast & Fallon (2023), "Selective recording of
# physiologically evoked neural activity in a mixed autonomic nerve using a minimally invasive
# array", doi:10.1063/5.0164951, on SPARC:391.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: paper/10.1063-5.0164951.txt, the article as served by Europe PMC (PMC10625482, JATS XML
# flattened), with the main text, Methods, Tables I to III and figure legends. No PDF was supplied, so
# no figure was seen; the figures are known only from their legends and the Results.
# NOT READ: the supplementary material (supplementary Table 1), which is cited but not supplied. By the
# paper's description it holds only the urodynamic parameters (IVI, TP, OP, CP, BP) before and after
# each intervention and their RM one-way ANOVAs. No neural result rests on it. The paper's urodynamic
# outcomes are stated nowhere else, so they have no claim here.
#
# Code read: none. The paper links none. The analysis was done in "customized IGOR Pro 9 software" and
# GraphPad Prism 4 (Methods), and the Data Availability statement offers data on request only. No detail
# below is settled by code.
# Dataset: only the title and the one-sentence description on the archive were read (recording and
# analysis of extracted signals from the pelvic nerve during cystometry in anesthetized rats).
#
# Data the paper used (Methods; Tables I and III).
# - Animals. 12 male Sprague-Dawley rats, 8 to 11 weeks old, urethane anesthesia (1.1 to 1.3 g/kg),
#   non-recovery.
# - Array (LINE). Four platinum electrodes on the left or right pelvic nerve. E1-E2 and E3-E4 are 0.75 mm
#   apart; the two pairs are 3.25 mm apart, centre to centre. Conduction velocity is 3.25 mm over the
#   latency or lag.
# - Electrically evoked responses (ECAPs), n = 12 rats. Biphasic pulse, 100 us per phase, 50 us gap, 10 Hz,
#   0 to 1.6 mA. Two sets of recordings, averaged from a total of 100 responses, 100 kHz, 300 to 5000 Hz,
#   gain 100. Threshold is the lowest current giving at least 0.05 uV. S12R34 stimulates E1-E2 and records
#   E3-E4; S34R12 is the reverse.
# - Cystometry. Saline at 9 ml/h for 30 to 60 min until voids were reproducible; bladder pressure recorded
#   with the nerve signal on a Blackrock system.
# - Nerve activity in cystometry. Two bipolar recordings, Rec 1 (E1-E2) and Rec 2 (E3-E4), gain 100, 110 to
#   3000 Hz. Their sampling rate is not given.
# - Interventions (Table III). Capsaicin 0.3 uM intravesical (3 rats, 13 control and 15 intervention voids);
#   PGE2 100 uM intravesical (2 rats, 9 and 9); accessory nerve intervention (5 rats, 20 and 21); pelvic
#   nerve intervention proximal to the array (3 rats, 13 and 10).
#
# Method shared by the claims on evoked activity (Methods, Recording and cross-correlation analysis).
# - Average cross correlation. Rec 1 against Rec 2 over large segments, "typically 30 s". Negative lag is
#   afferent, positive lag is efferent, zero lag is far-field EMG.
# - Heatmap. Cross correlation in segments of 50 ms with 25 ms overlap ("typical"). The activity of a neural
#   class over time is the heatmap's value at that class's lag.
# - RMS. Sliding, 2-s rectangular window with 0.5-s overlap (Results, on Figure 6).
#
# Details the paper leaves open, with the readings its text allows. Criteria refer to them by letter.
# - Open A, scale of the cross correlation. (A1) normalised to a coefficient, as "strength of the
#   correlation" suggests; (A2) not normalised. It matters for percentage changes and for R2.
# - Open B, segment for a void's average cross correlation. (B1) the mean of the heatmap over the whole
#   void's recording, as the Results say for Figure 3(b-4); (B2) one 30-s segment holding the void
#   contraction, as the Methods' typical length suggests.
# - Open C, the peak value. (C1) the value at one fixed lag per rat, the lag of the control peak, as
#   "tracking the cross correlation at the appropriate lag" suggests; (C2) the local peak of each void
#   inside Table III's lag range for the intervention.
# - Open D, the Student t-test on control and intervention voids. (D1) unpaired; (D2) paired by order. The
#   Methods say "paired" only for the correlation comparison. "n = 5 voids" may be per condition or in all.
# - Open E, urodynamic marks. The Methods cite other papers for TP, OP, CP and BP and give no detection
#   rule. From the Results, TP is the pressure at the beginning of the voiding contraction, OP to CP is the
#   phase in which urine is expelled in pulsatile bursts, and BP is the baseline (minimum) pressure
#   after it. Marks supplied with the recordings are used first; otherwise these definitions.
# - Open F, the example rat. The paper gives no identifier for the rat of any figure. If the recordings do
#   not identify it, every eligible rat is run and all are shown; an example claim is reproduced when one
#   rat meets the whole criterion, and the number of rats that do is reported.
# - Lags are read to one sample. Where 10% of a lag is less than one sampling interval, one sampling interval
#   is the tolerance.
#
# Inconsistencies in the paper, noted for the author.
# - E1-E2 is the pair closest to the spine in the Results and Figure 3 legend, and the pair closest to the
#   bladder in the Table I note. The sign rule (negative lag is afferent) is stated throughout.
# - The C-fiber lag of the example rat is -3.56 ms (Results), -3.55 ms (Figure 4), -3.7 ms (Results, on
#   Figure 3(c)) and 5.7 ms (Figure 3 legend, for both ECAP and cross correlation).
# - The capsaicin rats' lags are -0.2 ms in the example, "-0.4 and -0.25 ms" in the text, -0.2 to -0.4 ms in
#   Table III, and -0.3, -0.4 and -0.3 ms in the pressure analysis. The Discussion gives -1 ms for the
#   latter.
# - Accessory nerve cuts number five rats in one sentence and four in another. Table III's -76 +/- 18.1% over
#   5 subjects is what three rats at -100%, one at -73% and the TTX rat at -7% give (-76.0 +/- 18.0), so
#   the table appears to pool four cuts with the TTX rat. Its lag range (-0.88 to -1.1 ms) leaves out the
#   -0.3 ms of the example in Figure 5(b-1).
# - Proximal pelvic nerve interventions are n = 4 in one place and 3 rats in Table III and another. Two
#   rats at -100% and one at -70% give Table III's -90 +/- 10%.
# - Figure 5's tests are on n = 5 voids; its legend averages three voids.
# - The Methods print velocity as lag/distance; the numbers are distance/lag.
schema_version: 2
paper: doi:10.1063/5.0164951
claims:
- id: fig2-synthetic-model
  statement: In a synthetic model of two noisy recordings, the cross correlation separates efferent activity
    (positive lag, about 1 ms), fast and slow afferent activity (negative lags, about 1 and 4 ms) and EMG
    activity (zero lag).
  source: Figure 2 legend; Methods, Recording and cross-correlation analysis, paragraph 2
  quote: our model shows efferent activity (Eff, pink circle, ∼1 ms) and two populations of afferent (Aff,
    fast dotted green circle, ∼1 ms; slow dashed green circle, ∼4 ms) activity, as well as
    electromyographic (EMG) activity (lag 0 ms)
  criterion: A simulation that uses no recording. From the Methods, each signal is single cycles of a 500 to
    600 Hz sinusoid repeating 5 to 20 times per second; 1000 signals per neural type are summed after a
    random jitter of up to 100 ms, with delays between recordings of 1 ms (efferent), 1 ms (fast afferent)
    and 4 ms (slow afferent), plus EMG at zero delay and Gaussian noise. The two recordings are cross
    correlated in 50 ms segments with 25 ms overlap. Reproduced when the average cross correlation has
    local peaks within 10% of +1, -1 and -4 ms and one at 0 ms. Open are the relative amplitudes of the four
    components and the noise level (the paper says only "a low signal-to-noise ratio") and the timing of
    each population's bursts. Equal neural amplitudes with noise that puts the SNR at 0 dB and at -10 dB are
    the two readings, both shown.
- id: fig3a-ecap-example
  statement: In a representative rat, stimulating the pelvic nerve evoked three waveforms, with peaks at 1.1 ms
    (P1), 2.0 ms (P2) and 3.7 ms (P3) and thresholds of 128, 128 and 263 uA.
  source: Results, Electrically evoked pelvic nerve activity, paragraph 1; Figure 3(a)
  quote: waveforms evoked during suprathreshold stimulation had a positive peak at 1.1 ms (P1 indicated by green
    shading, threshold = 128 μ A), at 2.0 ms (P2 indicated by pink shading, threshold = 128 μ A), and at 3.7
    ms (P3 indicated by orange shading, threshold = 263 μ A)
  expected:
  - quantity: P1 latency
    value: 1.1
    tolerance: 0.11
    unit: ms
  - quantity: P2 latency
    value: 2.0
    tolerance: 0.2
    unit: ms
  - quantity: P3 latency
    value: 3.7
    tolerance: 0.37
    unit: ms
  - quantity: P1 threshold
    value: 128
    tolerance: 12.8
    unit: uA
  - quantity: P2 threshold
    value: 128
    tolerance: 12.8
    unit: uA
  - quantity: P3 threshold
    value: 263
    tolerance: 26.3
    unit: uA
  criterion: Averaged ECAPs in configuration S12R34. Latency is that of the positive peak; threshold is the
    lowest current giving a response of at least 0.05 uV (Methods). Reproduced when all six values are within
    tolerance in one rat; partially reproduced when the three latencies are and a threshold is not. The
    rat is open (Open F).
- id: table1-recording-efficiency
  statement: P2 was recorded in all 12 rats in both configurations; P1 in 92% (S12R34) and 67% (S34R12); P3, the
    slowest, in only 42% and 58%.
  source: Table I; Results, Electrically evoked pelvic nerve activity, paragraph 3
  quote: P1 and P2 responses were reliably recorded in most rats (n = 12), while P3 was only recorded in 42% of
    rats ... P1 responses recorded in only 67% of rats, while P2 was recorded in 100% of rats and P3 in 58% of
    rats
  expected:
  - quantity: rats with P1, S12R34
    value: 92
    tolerance: 9.2
    unit: "%"
  - quantity: rats with P2, S12R34
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: rats with P3, S12R34
    value: 42
    tolerance: 4.2
    unit: "%"
  - quantity: rats with P1, S34R12
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: rats with P2, S34R12
    value: 100
    tolerance: 10
    unit: "%"
  - quantity: rats with P3, S34R12
    value: 58
    tolerance: 5.8
    unit: "%"
  criterion: The percentage of the 12 rats with a response (Table I note), a response being one of at least 0.05
    uV at some current up to 1.6 mA (Methods). The latency window that assigns a peak to P1, P2 or P3 is not
    given. The readings are (a) the nearest of Table I's mean latencies; (b) order of latency within the
    rat.
- id: table1-latencies
  statement: P1, P2 and P3 have similar latencies in the two electrode configurations, about 1.4, 3.0 and 5.3 ms.
  source: Table I; Results, Electrically evoked pelvic nerve activity, paragraph 4
  quote: Similar latencies of P1, P2, and P3 waveforms were recorded by electrode configurations S12R34 and S34R12
  expected:
  - quantity: P1 latency, S12R34, mean over rats
    value: 1.4
    tolerance: 0.11
    unit: ms
  - quantity: P2 latency, S12R34, mean over rats
    value: 3.0
    tolerance: 0.17
    unit: ms
  - quantity: P3 latency, S12R34, mean over rats
    value: 5.3
    tolerance: 0.22
    unit: ms
  - quantity: P1 latency, S34R12, mean over rats
    value: 1.3
    tolerance: 0.14
    unit: ms
  - quantity: P2 latency, S34R12, mean over rats
    value: 3.0
    tolerance: 0.2
    unit: ms
  - quantity: P3 latency, S34R12, mean over rats
    value: 5.3
    tolerance: 0.22
    unit: ms
  criterion: Tolerances are the paper's SEMs. Latency is that of the positive peak, averaged over the rats with
    that response. The paper reports no test of latency, so "similar" is judged on the means. Reproduced when
    all six are within tolerance; partially reproduced when for each population the two configurations differ
    by no more than the sum of their two SEMs but a mean is out of tolerance. The current at which latency was
    read is not given. The readings are (a) at threshold; (b) at the highest current. Assignment to P1, P2 and
    P3 has the readings of table1-recording-efficiency.
  depends_on:
  - table1-recording-efficiency
- id: table1-conduction-velocities
  statement: Conduction velocities estimated from ECAP latencies are in the Aδ range for P1 (2.6 m/s) and the
    C-fiber range for P2 (1.1 to 1.2 m/s) and P3 (about 0.6 m/s).
  source: Table I; Results, Electrically evoked pelvic nerve activity, paragraph 4
  quote: When the center-to-center distance of 3.25 mm between electrode pairs E1–E2 and E3–E4 was used to
    estimate conduction velocities, values for P1 and P2/P3 were in the range reported for Aδ- and C-fiber
    afferents, respectively
  expected:
  - quantity: P1 velocity, S12R34, mean over rats
    value: 2.6
    tolerance: 0.24
    unit: m/s
  - quantity: P2 velocity, S12R34, mean over rats
    value: 1.2
    tolerance: 0.07
    unit: m/s
  - quantity: P3 velocity, S12R34, mean over rats
    value: 0.64
    tolerance: 0.07
    unit: m/s
  - quantity: P1 velocity, S34R12, mean over rats
    value: 2.6
    tolerance: 0.24
    unit: m/s
  - quantity: P2 velocity, S34R12, mean over rats
    value: 1.1
    tolerance: 0.07
    unit: m/s
  - quantity: P3 velocity, S34R12, mean over rats
    value: 0.6
    tolerance: 0.03
    unit: m/s
  criterion: Tolerances are the paper's SEMs. Velocity is 3.25 mm over the latency (Table I note), per rat, then
    averaged. Reproduced when all six means are within tolerance; partially reproduced when the mean of P1 is in
    the Introduction's Aδ range (1.3 to 21 m/s) and those of P2 and P3 are in its C-fiber range (0.15 to 1.3
    m/s) but a mean is out of tolerance.
  depends_on:
  - table1-latencies
- id: table1-threshold-configuration
  statement: Stimulation thresholds did not differ between the two electrode configurations, nor did configuration
    interact with neural population.
  source: Results, Electrically evoked pelvic nerve activity, paragraph 2; Table I
  quote: No difference in stimulation threshold measured with the two electrode configurations S12R34 and S34R12
    ... was detected by a mixed-effects model
  statistics:
  - about: interaction of configuration and neural population
    test: mixed-effects model
    statistic: F [1.2, 3.0] = 1.01
    p: 0.409
    n: 12 rats
  criterion: A claim of absence. A mixed-effects model of threshold with configuration (S12R34, S34R12),
    population (P1, P2, P3) and their interaction as fixed effects and rat as the repeated factor, with
    Greenhouse-Geisser correction (Statistics). Reproduced when neither the main effect of configuration nor
    the interaction has P < 0.05; not reproduced when either does. The paper gives F [1,11] = 1.94 for
    configuration without a P. The size of the difference is reported either way.
  depends_on:
  - table1-recording-efficiency
- id: table1-threshold-population
  statement: Stimulation threshold depends on neural population, with higher thresholds for P2 than P1, clearly so
    in configuration S34R12 (696 against 356 uA) and as a trend in S12R34 (695 against 528 uA).
  source: Results, Electrically evoked pelvic nerve activity, paragraph 2; Table I
  quote: a main effect of neural population ... was attributed to an increase in thresholds between P1 and P2
  statistics:
  - about: main effect of neural population
    test: mixed-effects model
    statistic: F [1.7, 19.0] = 5.01
    p: 0.021
    n: 12 rats
  - about: P2 against P1, S12R34
    test: Sidak's post hoc test
    p: 0.054
    corrected: Sidak
  - about: P2 against P1, S34R12
    test: Sidak's post hoc test
    p: 0.009
    corrected: Sidak
  expected:
  - quantity: P1 threshold, S12R34, mean over rats
    value: 528
    tolerance: 96.5
    unit: uA
  - quantity: P2 threshold, S12R34, mean over rats
    value: 695
    tolerance: 115
    unit: uA
  - quantity: P3 threshold, S12R34, mean over rats
    value: 722
    tolerance: 234.8
    unit: uA
  - quantity: P1 threshold, S34R12, mean over rats
    value: 356
    tolerance: 58.3
    unit: uA
  - quantity: P2 threshold, S34R12, mean over rats
    value: 696
    tolerance: 95.3
    unit: uA
  - quantity: P3 threshold, S34R12, mean over rats
    value: 670
    tolerance: 124.8
    unit: uA
  criterion: Tolerances are the paper's SEMs. The model of table1-threshold-configuration, then Sidak's post hoc
    test of P2 against P1 in each configuration. Reproduced when the main effect of population has P < 0.05,
    P2 exceeds P1 in S34R12 at P < 0.05, and the six means are within tolerance; partially reproduced when
    the two tests hold and a mean is out of tolerance.
  depends_on:
  - table1-recording-efficiency
- id: fig3b-fast-afferent-peak
  statement: During a saline-evoked void, the average cross correlation of a representative rat peaks at a lag of -1
    ms, an afferent population conducting at about 3.25 m/s, in the Aδ range.
  source: Results, Classification of physiologically evoked activity using cross-correlation analysis, paragraph 1;
    Figure 3(b-4)
  quote: The average cross correlation of the individual void exhibited a peak at lag −1 ms, indicating this neural
    population was afferent and had an approximate conduction velocity of 3.25 m/s, which is in the range for Aδ
    activity in the rat pelvic nerve
  expected:
  - quantity: lag of the fast afferent peak
    value: -1
    tolerance: 0.1
    unit: ms
  - quantity: conduction velocity of the fast afferent peak
    value: 3.25
    tolerance: 0.325
    unit: m/s
  criterion: Average cross correlation of Rec 1 and Rec 2 for one void, and for all five baseline voids (gray
    traces), with segments as in Open B. The peak is a local extremum at a negative lag; whether it must be
    positive is not said, so (a) a local maximum and (b) a local extremum of either sign are both shown.
    Reproduced when an individual void has the peak within tolerance; how many of the five voids have it is
    reported. The rat is open (Open F) and must be the same for the three fig3b claims.
- id: fig3b-slow-afferent-peak
  statement: The same average cross correlation has a second afferent peak at a lag of -3.56 ms, about 0.91 m/s, in
    the C-fiber range.
  source: Results, Classification of physiologically evoked activity using cross-correlation analysis, paragraph 1;
    Figure 3(b-4)
  quote: A second peak at lag −3.56 ms was afferent with an approximate conduction velocity of 0.91 m/s in the range
    of C-fiber activity
  expected:
  - quantity: lag of the slow afferent peak
    value: -3.56
    tolerance: 0.356
    unit: ms
  - quantity: conduction velocity of the slow afferent peak
    value: 0.91
    tolerance: 0.091
    unit: m/s
  criterion: As fig3b-fast-afferent-peak, in the same rat and void. The lags of -3.55 and -3.7 ms printed elsewhere
    for this peak are inside the tolerance; the 5.7 ms of the Figure 3 legend is not, and is taken as a
    misprint of 3.7 because the Results give 3.7 ms for the same comparison.
  depends_on:
  - fig3b-fast-afferent-peak
- id: fig3b-efferent-peak
  statement: The same average cross correlation has an efferent peak at a lag of +1.5 ms, about 2.17 m/s.
  source: Results, Classification of physiologically evoked activity using cross-correlation analysis, paragraph 1;
    Figure 3(b-4)
  quote: A peak with a positive lag (+1.5 ms) indicated it was efferent with an approximate conduction velocity of
    2.17 m/s
  expected:
  - quantity: lag of the efferent peak
    value: 1.5
    tolerance: 0.15
    unit: ms
  - quantity: conduction velocity of the efferent peak
    value: 2.17
    tolerance: 0.217
    unit: m/s
  criterion: As fig3b-fast-afferent-peak, in the same rat and void, at a positive lag.
  depends_on:
  - fig3b-fast-afferent-peak
- id: fig3c-ecap-lag-alignment
  statement: In the same rat, the peaks of the electrically evoked waveform align in time with those of the cross
    correlation (Aδ 1.1 against 1.0 ms, C-fiber 3.7 against 3.7 ms, efferent 2.0 against 1.5 ms).
  source: Results, Classification of physiologically evoked activity using cross-correlation analysis, paragraph 2;
    Figure 3(c)
  quote: The electrically evoked compound action potential (ECAP) waveform peaks align with peaks in the
    cross-correlation analysis (lags), with green shading indicating fast afferent, i.e., Aδ activity (ECAP
    latency
  expected:
  - quantity: Aδ, ECAP latency
    value: 1.1
    tolerance: 0.11
    unit: ms
  - quantity: Aδ, cross-correlation lag
    value: -1.0
    tolerance: 0.1
    unit: ms
  - quantity: C-fiber, ECAP latency
    value: 3.7
    tolerance: 0.37
    unit: ms
  - quantity: C-fiber, cross-correlation lag
    value: -3.7
    tolerance: 0.37
    unit: ms
  - quantity: efferent, ECAP latency
    value: 2.0
    tolerance: 0.2
    unit: ms
  - quantity: efferent, cross-correlation lag
    value: 1.5
    tolerance: 0.15
    unit: ms
  criterion: One suprathreshold ECAP and the average cross correlation of one void from the same rat, the ECAP
    reflected around zero. "Align" has no test; the paper's own largest mismatch is 0.5 ms (efferent).
    Reproduced when the six values are within tolerance; partially reproduced when each pair differs by no
    more than 0.5 ms and a value is out of tolerance. The legend's C-fiber values of 5.7 ms are treated as in
    fig3b-slow-afferent-peak and shown as a variant.
  depends_on:
  - fig3a-ecap-example
  - fig3b-fast-afferent-peak
  - fig3b-slow-afferent-peak
  - fig3b-efferent-peak
- id: fig4-filling-minimal
  statement: Afferent and efferent activity is minimal during bladder filling, before threshold pressure is reached.
  source: Results, Selective extraction of simultaneous patterns of neural activity during voiding, paragraph 1;
    Figure 4
  quote: Minimal afferent or efferent neural activity was detected during filling, i.e., before threshold pressure
    (TP) was reached
  criterion: Average over five saline voids of the sliding RMS of the heatmap at -1 ms (Aδ), -3.55 ms (C) and +1.5
    ms (efferent) (Figure 4 legend). The window is 2 s with 0.5-s overlap, stated for Figure 6 and assumed here.
    "Minimal" has no threshold in the paper. It is judged by order; reproduced when, for all three classes, the
    mean RMS before TP is below the mean RMS between OP and CP and is the lowest or within 10% of the lowest
    phase mean (filling, TP to OP, OP to CP, CP to BP); partially reproduced when this holds for one or two
    classes. The voids are aligned on (a) TP or (b) OP, as the paper does not say which. Marks as in Open E,
    scale as in Open A, rat as in Open F.
  depends_on:
  - fig3b-fast-afferent-peak
  - fig3b-slow-afferent-peak
  - fig3b-efferent-peak
- id: fig4-fast-afferent-timecourse
  statement: Aδ activity rises slightly with bladder pressure from threshold pressure, is maximal during voiding,
    continues while the bladder relaxes, and ceases at baseline pressure.
  source: Results, Selective extraction of simultaneous patterns of neural activity during voiding, paragraph 1;
    Figure 4, green trace
  quote: Maximum Aδ activity was detected during voiding, i.e., between opening pressure (OP) and closing pressure
    (CP) ... Following expulsion of urine Aδ activity continues during relaxation of the bladder back to baseline
    pressure (BP), after which Aδ activity abruptly ceases
  criterion: The averaged RMS trace at -1 ms of fig4-filling-minimal, with its readings. Reproduced when (i) the
    maximum lies between OP and CP, (ii) the slope of the trace on time between TP and OP is positive, (iii) the
    mean from CP to BP is above the filling mean, and (iv) the mean over the 10 s after BP is below the CP to BP
    mean. Partially reproduced when (i) and one or two of the others hold. The order of the phases is the paper's;
    the 10 s after BP is a choice the paper does not fix, and 5 s and 20 s are shown.
  depends_on:
  - fig4-filling-minimal
- id: fig4-slow-afferent-timecourse
  statement: C-fiber activity is minimal before threshold pressure, begins after Aδ activity, and falls faster than Aδ
    activity after closing pressure, with little left between closing and baseline pressure.
  source: Results, Selective extraction of simultaneous patterns of neural activity during voiding, paragraph 1;
    Figure 4, orange trace
  quote: C-fiber activity also exhibited a more rapid decrease than Aδ activity following CP, with little evidence of
    activity between CP and BP
  criterion: The averaged RMS trace at -3.55 ms, with the readings of fig4-filling-minimal. Each trace is scaled from
    its filling mean (0) to its maximum (1). Reproduced when (i) the C-fiber trace first passes half its maximum
    later than the Aδ trace and (ii) its scaled mean between CP and BP is lower than that of Aδ; partially
    reproduced when one holds. The paper gives no measure of onset or decay, so half maximum is a choice; 25% is
    shown as the other. The delay is garbled in the text ("∼tens after Aδ activity began", the unit missing) and
    is not used.
  depends_on:
  - fig4-filling-minimal
  - fig4-fast-afferent-timecourse
- id: fig4-efferent-timecourse
  statement: Most efferent activity occurs just before opening pressure and during the voiding phase, and stops
    abruptly as the bladder relaxes.
  source: Results, Selective extraction of simultaneous patterns of neural activity during voiding, paragraph 1;
    Figure 4, pink trace
  quote: The majority of efferent activity (+1.5 ms lag, approximate conduction velocity of 2.17 m/s, pink trace) was
    evident just prior to OP and during the voiding phase (OP to CP), activity ceasing abruptly during the
    relaxation phase of voiding
  criterion: The averaged RMS trace at +1.5 ms, with the readings of fig4-filling-minimal. Activity is the RMS above
    its filling mean, summed from TP to BP. Reproduced when more than half of it ("the majority") falls between
    just before OP and CP and the mean from CP to BP is below that from OP to CP. "Just prior to OP" has no
    duration; the readings are (a) from TP and (b) from one 2-s RMS window before OP.
  depends_on:
  - fig4-filling-minimal
- id: fig5a-capsaicin-example
  statement: In a representative rat, intravesical capsaicin significantly increased the peak correlation of fast
    afferent fibers (lag -0.2 ms, 16.3 m/s) compared with saline.
  source: Results, Increasing afferent activity, paragraph 1; Figure 5(a-1)
  quote: there was a significant increase (Student t-test, p = 0.039, n = 5 voids) in the peak correlation of fast
    afferent fibers (−0.2 ms lag, 16.3 m/s conduction velocity) during capsaicin infusion
  statistics:
  - test: Student t-test
    p: 0.039
    n: 5 voids
  expected:
  - quantity: lag of the fast afferent peak
    value: -0.2
    tolerance: 0.02
    unit: ms
  criterion: Per void, the peak of the average cross correlation of Rec 1 and Rec 2 near -0.2 ms, during saline and
    during capsaicin. Reproduced when the control peak is at the expected lag, the mean peak is higher with
    capsaicin and the t-test has P < 0.05. Readings as in Open A to D (scale, segment, peak value, pairing), rat as
    in Open F. Which voids of each condition were taken is not said; the readings are the last five and all of
    them.
- id: table3-capsaicin-increase
  statement: Across three rats, capsaicin raised the peak correlation of fast afferent activity by 185% over the saline
    control.
  source: Table III; Results, Increasing afferent activity, paragraph 1
  quote: rats displayed an increase in activity of fast afferent activity (lags tracked at −0.4 and −0.25 ms) during
    capsaicin infusion, with an overall increase in activity (compared to saline control) of +185 ± 26.4% (n = 3
    rats)
  expected:
  - quantity: change in peak correlation from control, mean over 3 rats
    value: 185
    tolerance: 26.4
    unit: "%"
  criterion: The tolerance is the paper's SEM. Per rat, 100 times (mean intervention peak minus mean control peak)
    over the mean control peak, then the mean over rats (Table III caption). Reproduced when the mean is within
    tolerance; partially reproduced when all three rats increase and it is not. Table III counts 11 responses in
    13 control voids and 14 in 15 capsaicin voids, so the average is over (a) the voids with a response or (b)
    all voids. Other readings as in Open A to C.
- id: fig5a-capsaicin-no-c-fiber-peak
  statement: No distinct correlation peak of the slower C-fibers was seen in the capsaicin experiments.
  source: Results, Increasing afferent activity, paragraph 1
  quote: However, no distinct correlation peak corresponding to the slower C-fibers was seen
  criterion: A claim of absence for which the paper names no test or threshold. The average cross correlation during
    capsaicin is searched at the negative lags of C-fibers, 2.5 to 21.7 ms (the Introduction's 0.15 to 1.3 m/s over
    3.25 mm). What makes a peak "distinct" is open. The readings are (a) a local peak larger than any at the
    positive lags of the same range, where no afferent can appear, and (b) a local peak at the same lag, within
    10%, in most voids of the rat. The claim is reproduced when neither finds a peak in any of the three rats and
    not reproduced when both do in one or more; the largest peak is reported either way.
  depends_on:
  - table3-capsaicin-increase
- id: fig5b-pge2-example
  statement: In a representative rat, intravesical PGE2 significantly increased the peak correlation of fast afferent
    activity (lag -0.3 ms, 10.8 m/s) compared with saline.
  source: Results, Increasing afferent activity, paragraph 2; Figure 5(b-1)
  quote: PGE2 significantly increased (Student t-test, p = 0.031, n = 5 voids), the peak correlation of fast afferent
    neural activity (−0.3 ms lag, approximate conduction velocity 10.8 m/s) compared to saline control
  statistics:
  - test: Student t-test
    p: 0.031
    n: 5 voids
  expected:
  - quantity: lag of the fast afferent peak
    value: -0.3
    tolerance: 0.03
    unit: ms
  criterion: As fig5a-capsaicin-example, for PGE2 and the peak near -0.3 ms, with the same readings. The rat is one of
    the two given PGE2 and later had its accessory nerve cut (Figure 5 legend).
- id: table3-pge2-increase
  statement: In both rats given PGE2 the peak correlation of afferent activity increased, by 40% on average.
  source: Table III; Results, Increasing afferent activity, paragraph 2
  quote: In both rats, we detected an increase in +40% ± 24% in the peak correlation of extracted afferent activity (n
    = 2 rats
  expected:
  - quantity: change in peak correlation from control, mean over 2 rats
    value: 40
    tolerance: 24
    unit: "%"
  criterion: The tolerance is the paper's SEM. Computed as in table3-capsaicin-increase, with its readings (7 responses
    in 9 control voids, 8 in 9 PGE2 voids; lags -0.34 to -0.53 ms). Reproduced when both rats increase and the mean
    is within tolerance; partially reproduced when both increase and it is not.
- id: fig5b-accessory-cut-example
  statement: In the rat previously given PGE2, cutting the accessory nerve significantly reduced, but did not abolish,
    the peak correlation of fast afferent activity (lag -0.3 ms).
  source: Results, Inhibiting afferent activity, paragraph 1; Figure 5(b-1) and legend
  quote: an accessory nerve cut significantly reduced (Student t-test, p = 0.029, n = 5 voids) the peak correlation of
    fast afferent neural activity (−0.3 ms lag red trace), which had previously been infused with intravesical PGE2
  statistics:
  - test: Student t-test
    p: 0.029
    n: 5 voids
  criterion: As fig5a-capsaicin-example, for the voids after the cut and the peak near -0.3 ms, in the rat of
    fig5b-pge2-example. What the cut is compared with is not clear. The readings are (a) the PGE2 voids just before
    it and (b) the saline control. Reproduced when the mean peak is lower after the cut with P < 0.05 and is still
    above zero ("reduced, but not abolished", Figure 5 legend). Readings of Open A to D apply.
  depends_on:
  - fig5b-pge2-example
- id: table3-accessory-reduction
  statement: Intervention on the accessory nerve reduced the correlation of afferent activity by 76% on average over five
    rats.
  source: Table III, Accessory nerve intervention
  inferred: The number is only in Table III (-76 ± 18.1, 5 subjects). The Results describe the rats one by one and do
    not state the mean.
  expected:
  - quantity: change in peak correlation from control, mean over 5 rats
    value: -76
    tolerance: 18.1
    unit: "%"
  criterion: The tolerance is the paper's SEM. Computed as in table3-capsaicin-increase, with an abolished response
    counted as -100%, which the Results' values for single rats require to give the table's means. Control is saline.
    The five subjects are open. The readings are (a) four rats with a cut and the one with TTX, which the
    single-rat values support (-76.0 with SEM 18.0), and (b) five rats with a cut, as one sentence of the Results
    says.
- id: accessory-cut-abolishes
  statement: Cutting the accessory nerve abolished the fast afferent response in three of four rats and reduced it by 73%
    in the fourth.
  source: Results, Inhibiting afferent activity, paragraph 1
  quote: fast afferent responses were abolished following accessory nerve cut. In the remaining one of four rats, the
    correlation of the afferent response decreased by –73%, compared to control (saline) correlation values
  expected:
  - quantity: rats with the response abolished, of 4
    value: 3
    tolerance: 0
    unit: rats
  - quantity: change in peak correlation in the remaining rat
    value: -73
    tolerance: 7.3
    unit: "%"
  criterion: The count is exact. Control is saline. The paper gives no rule for "abolished". The readings are (a) no
    local peak within 10% of the control lag in the average cross correlation after the cut and (b) a peak no
    larger than the largest at lags beyond those of any fiber class (above 21.7 ms, 3.25 mm at 0.15 m/s).
    Reproduced when three rats are abolished and the fourth is within tolerance; partially reproduced when all
    four are reduced and the count or the value differs. Readings of Open A to C apply.
  depends_on:
  - table3-accessory-reduction
- id: accessory-ttx-small-decrease
  statement: In one rat, TTX on the accessory nerve lowered the correlation of Aδ activity (16.3 m/s) by only 7%.
  source: Results, Inhibiting afferent activity, paragraph 2
  quote: resulted in a small −7% decrease in the correlation of A-δ activity (16.3 m/s), compared to control correlation
    values
  expected:
  - quantity: change in peak correlation from control
    value: -7
    tolerance: 0.7
    unit: "%"
  criterion: As table3-capsaicin-increase for one rat, at the lag of 16.3 m/s (-0.2 ms). Reproduced when the change is
    within tolerance; partially reproduced when it is a decrease smaller than that of every rat with a cut.
    Readings of Open A to C apply.
- id: fig5c-pelvic-cut-example
  statement: In a representative rat, cutting the pelvic nerve proximal to the array significantly reduced the peak
    correlation of efferent activity (lag +1.5 ms, 2.17 m/s).
  source: Results, Inhibiting efferent activity, paragraph 1; Figure 5(c-1)
  quote: a pelvic nerve cut significantly reduced (Student t-test, p < 0.001, n = 5 voids), the peak correlation of
    efferent neural activity (+1.5 ms lag, approximate conduction velocity
  statistics:
  - test: Student t-test
    p: 0.001
    p_relation: "<"
    n: 5 voids
  expected:
  - quantity: lag of the efferent peak, control
    value: 1.5
    tolerance: 0.15
    unit: ms
  criterion: As fig5a-capsaicin-example, for the voids after the proximal cut and the peak near +1.5 ms, against saline
    control. Reproduced when the control peak is at the expected lag and the mean peak is lower after the cut with
    P < 0.05, the paper's threshold; whether P < 0.001 also holds is reported. The legend calls the response
    abolished, judged as in accessory-cut-abolishes and reported. Readings of Open A to D and F apply.
- id: table3-pelvic-reduction
  statement: Blocking the pelvic nerve proximal to the array reduced the correlation of efferent activity by 90% on
    average, abolishing it in two of three rats and lowering it by 70% in the third.
  source: Results, Inhibiting efferent activity, paragraph 1; Table III, Pelvic nerve intervention
  quote: the correlation of efferent responses was abolished in two of three rats following pelvic nerve intervention. In
    the remaining one of three rats, the correlation of efferent responses decreased by 70% compared to control
    correlation values
  expected:
  - quantity: change in peak correlation from control, mean over 3 rats
    value: -90
    tolerance: 10
    unit: "%"
  - quantity: rats with the response abolished, of 3
    value: 2
    tolerance: 0
    unit: rats
  - quantity: change in peak correlation in the remaining rat
    value: -70
    tolerance: 7
    unit: "%"
  criterion: The tolerance of the mean is the paper's SEM; the count is exact. Computed as in
    table3-capsaicin-increase, at lags +1.45 to +2.30 ms, with an abolished response counted as -100% and judged as
    in accessory-cut-abolishes. The interventions are a cut or crush, lidocaine (one rat) and TTX (one rat).
    Reproduced when all three values match; partially reproduced when all rats decrease and a value does not. The
    section also says n = 4; if four rats have the intervention, every set of three is shown along with all four.
- id: table3-response-counts
  statement: Neural responses were extracted from most control voids (11 of 13, 7 of 9, 18 of 20, 13 of 13), from most
    voids with capsaicin (14 of 15) or PGE2 (8 of 9), and from few after accessory (2 of 21) or pelvic (2 of 10)
    nerve intervention.
  source: Table III
  inferred: The counts are only in Table III; no sentence of the paper states them.
  expected:
  - quantity: responses in capsaicin voids, of 15
    value: 14
    tolerance: 1.4
    unit: responses
  - quantity: responses in PGE2 voids, of 9
    value: 8
    tolerance: 0.8
    unit: responses
  - quantity: responses in voids after accessory nerve intervention, of 21
    value: 2
    tolerance: 0.2
    unit: responses
  - quantity: responses in voids after pelvic nerve intervention, of 10
    value: 2
    tolerance: 0.2
    unit: responses
  - quantity: control responses, capsaicin rats, of 13
    value: 11
    tolerance: 1.1
    unit: responses
  - quantity: control responses, PGE2 rats, of 9
    value: 7
    tolerance: 0.7
    unit: responses
  - quantity: control responses, accessory nerve rats, of 20
    value: 18
    tolerance: 1.8
    unit: responses
  - quantity: control responses, pelvic nerve rats, of 13
    value: 13
    tolerance: 1.3
    unit: responses
  criterion: A void has a response when its average cross correlation has a peak at the lag range of Table III. The
    paper gives no detection rule; the readings are the two of accessory-cut-abolishes, applied per void.
    Reproduced when all counts are within tolerance; partially reproduced when responses are found in more than half
    of the control, capsaicin and PGE2 voids and in fewer than half after each nerve intervention.
- id: fig6b1-extracted-weak
  statement: In a representative rat, the extracted Aδ activity (lag -0.3 ms) correlates only weakly with bladder pressure
    in the 120 s before opening pressure (R2 = 0.234).
  source: Results, Correlation of integrated neural activity with bladder pressure, paragraph 1; Figure 6(b-1)
  quote: There was a weak correlation between extracted Aδ (−0.3 ms lag, 10.8 m/s) afferent activity and void pressure
    bladder
  statistics:
  - test: Pearson's correlation
    statistic: R2 = 0.234
    p: 0.05
    p_relation: "<"
    n: 5 voids of one rat
  expected:
  - quantity: R2, extracted Aδ activity against pressure
    value: 0.234
    tolerance: 0.0234
  criterion: Pearson's correlation, from 120 s before OP to OP, of the heatmap's value at -0.3 ms (50 ms segments, 25 ms
    overlap) with bladder pressure at the same times, over five saline voids. Reproduced when R2 is within
    tolerance with P < 0.05. How the voids are combined is not said. The readings are (a) the samples of all voids
    pooled in one correlation, as Figure 6(b-1) overlays them; (b) one correlation per void, R2 averaged; (c) the
    average trace over voids against average pressure. When voids are less than 120 s apart the window (d) is kept
    whole or (e) starts at the end of the void before. The extracted activity is used (f) as signed or (g)
    rectified. Scale as in Open A, OP as in Open E, rat as in Open F.
- id: fig6b1-rms-weak
  statement: In the same rat, the sliding RMS of the extracted Aδ activity correlates with bladder pressure with R2 =
    0.488.
  source: Results, Correlation of integrated neural activity with bladder pressure, paragraph 1; Figure 6(b-1)
  quote: there was a weak correlation between the RMS of the extracted afferent activity and pressure during the five
    voids
  statistics:
  - test: Pearson's correlation
    statistic: R2 = 0.488
    p: 0.05
    p_relation: "<"
    n: 5 voids of one rat
  expected:
  - quantity: R2, RMS of extracted Aδ activity against pressure
    value: 0.488
    tolerance: 0.0488
  criterion: As fig6b1-extracted-weak, with the RMS of the extracted activity in 2-s rectangular windows with 0.5-s
    overlap (a step of 1.5 s), in the same rat and voids and with readings (a) to (e). Pressure is taken as its mean
    in the window or its value at the window's centre; both are shown. Reproduced when R2 is within tolerance with
    P < 0.05.
  depends_on:
  - fig6b1-extracted-weak
- id: fig6b2-integrated-strong
  statement: In the same rat, the integrated Aδ activity correlates strongly with bladder pressure (R2 = 0.77).
  source: Results, Correlation of integrated neural activity with bladder pressure, paragraph 1; Figure 6(b-2)
  quote: In contrast, integration of the extracted afferent activity was strongly correlated with bladder pressure
  statistics:
  - test: Pearson's correlation
    statistic: R2 = 0.77
    p: 0.05
    p_relation: "<"
    n: 5 voids of one rat
  expected:
  - quantity: R2, integrated Aδ activity against pressure
    value: 0.77
    tolerance: 0.077
  criterion: As fig6b1-extracted-weak, with the running integral of the extracted activity, starting from zero 120 s
    before each OP and ending at OP, in the same rat and voids and with readings (a) to (g). Reproduced when R2 is
    within tolerance with P < 0.05 and the correlation is positive. A running integral rises with time by
    construction, as pressure does in filling; the R2 of time alone against pressure is shown beside it and does not
    decide the outcome.
  depends_on:
  - fig6b1-extracted-weak
- id: fig6-integrated-strongest
  statement: Integrated Aδ activity correlates with bladder pressure more strongly than the extracted activity or its RMS.
  source: Discussion, paragraph 7 (Correlation of bladder pressure with extracted integrated neural recordings); Figure
    6(b-1) and 6(b-2)
  quote: The use of integrated Aδ activity resulted in stronger correlations than using extracted afferent activity or the
    RMS of the extracted afferent activity
  criterion: The R2 values of the three fig6b claims in the same rat, each under the same reading. The paper shows the
    comparison in one rat and tests no difference. Reproduced when the R2 of the integral is higher than both others;
    partially reproduced when it is higher than one. The same order in the other rats is reported.
  depends_on:
  - fig6b1-extracted-weak
  - fig6b1-rms-weak
  - fig6b2-integrated-strong
- id: integrated-pressure-saline-rats
  statement: Integrated Aδ activity correlated significantly with void pressure in each of three rats during saline (R2 =
    0.77, 0.66 and 0.56), a mean R2 of 0.66.
  source: Results, Correlation of integrated neural activity with bladder pressure, paragraph 2
  quote: integrated Aδ afferent activity significantly correlated with void pressures ( p < 0.05), which equated to R 2 =
    0.77 (−0.3 ms lag, Rat 1), R 2 = 0.66 (−0.4 ms lag, Rat 2), and R 2 = 0.56 (−0.3 ms lag, Rat 3). This gave an
    average R 2 of 0.66 ± 0.06 (n = 3 total)
  statistics:
  - about: each of the three rats
    test: Pearson's correlation
    p: 0.05
    p_relation: "<"
    n: 3 consecutive voids per rat
  expected:
  - quantity: mean R2 over 3 rats, saline
    value: 0.66
    tolerance: 0.06
  - quantity: R2, Rat 1, saline
    value: 0.77
    tolerance: 0.077
  - quantity: R2, Rat 2, saline
    value: 0.66
    tolerance: 0.066
  - quantity: R2, Rat 3, saline
    value: 0.56
    tolerance: 0.056
  criterion: As fig6b2-integrated-strong, over three consecutive saline voids in each of the three rats later given
    capsaicin, at -0.3, -0.4 and -0.3 ms, with the same readings. The tolerance of the mean is the paper's SEM.
    Reproduced when the correlation is significant in all three rats and the mean is within tolerance; partially
    reproduced when it is significant in all three and the mean is not. The values per rat are compared and
    reported. Which three consecutive voids were used is not said; the readings are the last three before capsaicin
    and every run of three.
- id: integrated-pressure-capsaicin-unaffected
  statement: Capsaicin did not change the strength of the correlation between integrated Aδ activity and bladder pressure
    (mean R2 0.59 against 0.66 with saline).
  source: Discussion, paragraph 7 (Correlation of bladder pressure with extracted integrated neural recordings); the mean
    and P are printed only in the Abstract
  quote: we also showed the strength of correlation was not affected following intravesical infusion with capsaicin
  statistics:
  - about: R2 with capsaicin against saline
    test: paired Student t-test
    p: 0.54
    n: 3 rats
  expected:
  - quantity: mean R2 over 3 rats, capsaicin
    value: 0.59
    tolerance: 0.14
  criterion: A claim of absence. A paired Student t-test (Statistics) on the R2 of the three rats, saline against
    capsaicin, each from three consecutive voids as in integrated-pressure-saline-rats. The Abstract does not name the
    test; the Statistics section gives the paired test for this comparison, and the six printed R2 values give P of
    about 0.55 with it. Reproduced when P is 0.05 or more and the capsaicin mean is within tolerance (the paper's
    SEM); not reproduced when P < 0.05; partially reproduced when P is 0.05 or more and the mean is out of tolerance.
    The mean difference and its confidence interval are reported, as three rats can show only a large effect.
  depends_on:
  - integrated-pressure-saline-rats
- id: integrated-pressure-capsaicin-by-rat
  statement: With capsaicin the correlation of integrated Aδ activity with pressure stayed similar in two of three rats (R2
    = 0.66 and 0.78) and was abolished in the third (R2 = 0.33).
  source: Results, Correlation of integrated neural activity with bladder pressure, paragraph 2
  quote: The correlation of integrated Aδ afferent activity with void pressures remained similar in two of three rats ...
    The correlation in Rat 3 was abolished by the presence of capsaicin
  expected:
  - quantity: R2, Rat 1, capsaicin
    value: 0.66
    tolerance: 0.066
  - quantity: R2, Rat 2, capsaicin
    value: 0.78
    tolerance: 0.078
  - quantity: R2, Rat 3, capsaicin
    value: 0.33
    tolerance: 0.033
  criterion: As integrated-pressure-saline-rats, for three consecutive voids during capsaicin at the same lags. Reproduced
    when the three values are within tolerance; partially reproduced when two rats change by no more than 0.12 (the
    largest change the paper calls similar) and the third falls by more. The paper calls R2 = 0.33 "abolished" without
    a test, so the P of that rat's correlation is reported and does not decide the outcome.
  depends_on:
  - integrated-pressure-saline-rats
EOF
python tools/claims_check.py claims/payne-2023.yaml paper/10.1063-5.0164951.txt; echo exit $?
grep -niw "rather" claims/payne-2023.yaml; grep -n "—" claims/payne-2023.yaml
python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/payne-2023.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
import statistics as s
from math import sqrt
for v in([.77,.66,.56],[.66,.78,.33],[-100,-100,-100,-73,-7],[.11,-.12,.23]): print(s.mean(v),s.stdev(v)/sqrt(len(v)))
from scipy import stats
print(stats.ttest_rel([.77,.66,.56],[.66,.78,.33]))
EOF
git status --short
```

**Agent calls Bash**

```bash
awk '/^## DISCUSSION/{f=1;next}/^## CONCL/{f=0} f&&length>0{n++; print n": "substr($0,1,90)}' paper/10.1063-5.0164951.txt
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/payne-2023.yaml` with 34 claims, and the quote checker passes with 0 problems. The supplement was not supplied, but no claim needed it.

**Text read**
- I read the full article as served by Europe PMC (PMC10625482): main text, Methods, Tables I to III and legends.
- There was no PDF, so I saw no figures.
- The paper links no code. The analysis used custom IGOR Pro software, and data are offered on request only.
- For the dataset, I read only its title and description on the archive.

**Missing: supplementary Table 1**
- By the paper's description it holds only bladder (urodynamic) parameters and their ANOVAs. No neural result rests on it, so I went ahead.
- The urodynamic outcomes are given only there, so they have no claim. If you supply the table, claims can be added.

**Claims**

| | Count |
|---|---|
| Claims | 34 |
| With a quote | 32 |
| Inferred (numbers only in Table III) | 2 |
| With statistics | 11 |
| With expected values | 25 |
| With a criterion | 34 |

`fig2-synthetic-model` is a simulation and uses no recordings.

**Details left open, with the readings named**
- **Cross-correlation scale:** normalised or not.
- **Segment per void:** the whole-void heatmap mean, or one 30 s segment.
- **Peak value:** at a fixed lag, or each void's local peak.
- **Control against intervention t-test:** unpaired or paired, and which voids were used.
- **Pressure correlation:**
  - voids pooled, taken one by one, or averaged
  - signed or rectified activity
  - the 120 s window kept whole, or cut at the previous void
- **"Abolished", "distinct peak" and response detection:** the paper gives no threshold, so two readings are named for each.
- **Accessory nerve cut example:** compared with the PGE2 voids or with saline.
- **ECAP peaks:** how they are assigned to P1, P2 and P3, and the current at which latency was read.
- **Pressure marks (TP, OP, CP, BP):** no detection rule, so supplied marks come first, then the paper's verbal definitions.
- **Example rats:** never identified, so every eligible rat is run.
- **Figure 4 wording ("minimal", "more rapid"):** the paper gives no measure. The ordinal tests and cut-offs are my choices, and most are marked as such in the criteria.

**Problems in the paper, noted in the file**
- **P = 0.54 for capsaicin:** this value and the 0.59 mean appear only in the Abstract. The claim quotes the Discussion, and the six printed R² values give P of about 0.55 with a paired t-test.
- **Accessory nerve mean (-76 ± 18.1%):** it matches four cut rats plus the TTX rat, not the five cuts one sentence states.
- **Conflicting details:** the paper disagrees with itself on which electrode pair is nearer the spine, the C-fiber lag (3.55 to 5.7 ms), the capsaicin lags and the number of pelvic nerve rats.

## End of run

13 turns, 4 minutes, $1.34 at API prices, result: success.
