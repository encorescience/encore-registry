# bender-2026 · claims · run 51993914771

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^## Reader[\\s\\S]*?\\n## ",
 "path": "docs/protocol.md",
 "multiline": true,
 "output_mode": "content",
 "head_limit": 0
}
```

```
43:## Reader
44:
45:### 1. Get the paper
46:
47:The workflow puts the paper's full text, and its PDF where there is one, under
48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
49:the PDF only to read a figure or a table the text garbles. If the full text is
50:not there, or lacks the Methods or a supplement the results rest on, stop:
51:write no claims, and end with a report that names what is missing, so that it
52:can be supplied. Never write claims from the abstract. Do not copy figures.
53:Do not look at the dataset's data: its title and description on the archive
54:are enough to know which paper and which experiments it is meant to hold. A
55:data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56:documentation) is a longer description, to be read for that alone; it is not
57:the paper, and no claim comes from it.
58:
59:### 2. Read the paper's code
60:
61:Read the code the paper links to before writing criteria. Say what it holds,
62:and record the repository and commit read. Where the Methods leave a choice
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper papers 2>&1 | grep -v yaml | head -40; ls papers/datasets/bender* datasets 2>&1 | grep -i -E "bender|655" ; cat papers/datasets/bender-2026.yaml; wc paper/*; head -c 60000 paper/*.txt | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +27900 paper/*.txt | head -c 26000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,60p tools/claims_check.py; ls schema* schemas 2>/dev/null; grep -l "sparc" claims/*.yaml | head; for f in $(grep -l "archive: sparc" claims/*.yaml | head -1); do head -150 $f; done
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 208 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "github|sparc|osf|zenodo|data availab|supplement|code" paper/*.txt | cut -c1-600; curl -sL -m 60 https://api.pennsieve.io/discover/datasets/655 | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; tail -c 300 paper/*.txt; git log --oneline | head -3; curl -sL -m 40 https://cosmiic.org | grep -oiE 'href="[^"]*(github|docs|gamma)[^"]*"' | sort -u | head -20; curl -s -m 40 "https://api.github.com/orgs/cosmiic-inc/repos?per_page=100" | grep -E '"(full_name|description)"' | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python - <<'E'
from math import sqrt,erfc
from itertools import product
from functools import lru_cache
@lru_cache(None)
def c(m,n,u):
    if u<0: return 0
    if m==0 or n==0: return int(u==0)
    return c(m-1,n,u-n)+c(m,n-1,u)
tot=sum(c(9,9,u) for u in range(82))
s=sqrt(81*19/12)
for u2 in range(0,81):
    u=u2/2; d=40.5-u
    a=erfc(d/s/sqrt(2)); b=erfc(max(d-.5,0)/s/sqrt(2))
    ex=2*sum(c(9,9,k) for k in range(int(u)+1))/tot if u==int(u) else None
    if any(abs(x-p)<.06*p for x in (a,b) for p in (.0040,.0011,.0631,.0273,.0521,.7239)): print(u,round(a,4),round(b,4),ex and round(ex,4))
E
```

```
3.0 0.0009 0.0011 0.0003
3.5 0.0011 0.0013 None
7.5 0.0036 0.0041 None
8.0 0.0041 0.0047 0.0028
15.0 0.0243 0.0273 0.0244
15.5 0.0273 0.0305 None
18.0 0.0469 0.0521 0.0503
18.5 0.0521 0.0576 None
19.0 0.0576 0.0637 0.0625
19.5 0.0637 0.0703 None
35.5 0.6588 0.6911 None
36.0 0.6911 0.7239 0.7304
36.5 0.7239 0.7573 None
37.0 0.7573 0.7911 0.7962
```

**Agent**

The paper text is complete, but there is no PDF or supplement and no analysis code. I'm checking the one site the paper links to, then writing the claims.

**Agent calls Bash**

```bash
for u in https://cosmiic.org https://docs.cosmiic.org; do echo "== $u"; curl -sL -m 40 -o $TMPDIR/p.html -w '%{http_code} %{url_effective}\n' $u; grep -oiE 'href="[^"]*"' $TMPDIR/p.html | sort -u | grep -iE 'git|gamma|osf|software|source|docs' | head -40; grep -oiE '.{60}GAMMA.{60}' $TMPDIR/p.html | head -5; done; grep -L '^dataset:' claims/*.yaml | wc -l; grep -l '^dataset:' claims/*.yaml | wc -l
```

```
== https://cosmiic.org
200 https://cosmiic.org/
href="https://docs.cosmiic.org/Implantables/BP2-Module"
href="https://docs.cosmiic.org/Implantables/Electrodes"
href="https://docs.cosmiic.org/Implantables/NetworkCable"
href="https://docs.cosmiic.org/Implantables/PG4-Module"
href="https://docs.cosmiic.org/Implantables/PM-Module"
href="mailto:[removed: an e-mail address]"
== https://docs.cosmiic.org
200 https://docs.cosmiic.org/
href="#navigating-the-docs-site"
href="/Resources/ExampleProjects"
href="/category/resources"
href="/category/software"
href="https://docs.cosmiic.org/"
href="https://docusaurus.io/docs/docusaurus.config.js/#baseUrl"
href="https://github.com/COSMIIC-Community"
href="https://github.com/COSMIIC-Community/COSMIIC-Documentation/blob/main/docs/Welcome.md"
href="mailto:[removed: an e-mail address]"
372
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s -m 40 "https://api.github.com/orgs/COSMIIC-Community/repos?per_page=100" | python -c "
import json,sys
d=json.load(sys.stdin)
print(d if isinstance(d,dict) else '\n'.join(f\"{r['full_name']} | {r['language']} | {r['description']}\" for r in d))"
curl -s -m 40 "https://api.github.com/search/code?q=org:COSMIIC-Community+GAMMA" | head -c 300
curl -s -m 40 "https://api.github.com/repos/COSMIIC-Community/COSMIIC-Documentation/git/trees/main?recursive=1" | grep -iE '"path".*(gamma|fuzzy|vagus|heart)' | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/bender-2026.yaml <<'E'
# Claims for Bender, Green, Thakkar, Zimmerman, Elazab, Kilgore & Vrabec (2026), IEEE Trans Neural
# Syst Rehabil Eng, "Single-Electrode, Bidirectional Control of Heart Rate via Vagus Nerve
# Modulation in Rat Model". Its data are in SPARC dataset 655 (doi:10.26275/5cwo-mkpz).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md, reader role.
#
# Text read: the open access full text in Europe PMC (PMC13021142, JATS flattened,
# paper/10.1109-tnsre.2026.3663907.txt), with Methods, Results, Discussion and figure legends.
# The paper cites no supplement. No PDF was supplied, so the figures were not seen; claims rest
# on the text and the legends. The displayed equations (heart rate error, controller output) are
# missing from the text; no criterion needs them.
#
# Code: the paper links no analysis code. Metrics were calculated in Spike2 v10 (CED) and
# statistics in JMP Pro 18; the controller was custom LabVIEW 2024 software. The paper names
# COSMIIC.org as the source of the stimulator; its public repositories
# (github.com/COSMIIC-Community), listed by name and description on 2026-12-26, show hardware,
# firmware and documentation, and none described as this controller or this analysis. No
# criterion takes a detail from code. The archive's record also names a protocol
# (doi:10.17504/protocols.io.8epv5yo56l1b/v1). The paper does not cite it and it was not read.
#
# Data the paper used. Six male Sprague-Dawley rats (about 7 to 11 weeks, 400 to 600 g),
# isoflurane. Two bipolar platinum electrodes on the right cervical vagus, which was crushed
# proximal to both; left vagus cut. The proximal (perturbation) electrode gave a synthetic vagal
# tone; the distal (control) electrode gave 1 to 30 Hz stimulation or 10 kHz block (KHFAC),
# chosen by a fuzzy logic controller at 2 Hz. Nine sets (one rat gave 2, another 3, so the
# other four gave 1 each), each of three trials in random order with controller gains 2, 5 and
# 10 (27 trials), and a calibration before each set. Four more trials, from one preliminary
# animal, had the perturbation and no control. The first experiment used a different stimulator
# from the other five.
# A trial: brief (<30 s) maximal 30 Hz test stimulation, whose lowest heart rate is 0%; at least
# 2 min of recovery, whose resting heart rate is 100%; controller on with the setpoint at 50%;
# 2 min of controller alone; 1 to 30 Hz on the perturbation electrode in 1 Hz, 10 s steps
# (5 min); back to 1 Hz (5 min); 2 min of controller alone; controller off. The controller is on
# for 840 s.
# Measured variables: three-lead ECG; heart rate; amplitude and frequency envelopes of both
# electrodes.
#
# Details the paper leaves open, with the readings named in the criteria:
# - the heart rate signal of the analysis (fig5b-gain2-too-slow);
# - the window of the 100% resting heart rate (fig5b-gain2-too-slow);
# - what "above and below this range 5 times" counts, and which category wins when a trial meets
#   both the oscillating and the slow rule (fig6-gain2-slow);
# - the form of the rank-sum p-value (fig7-gain2-slower-than-5-and-10);
# - one calibration value per rat or per set, the form of the linear fit, and which amplitude is
#   the block starting amplitude (the fig4 claims);
# - how "decrease and increase", "a slight spike" and "typically" are judged (fig5a, fig5c, fig3).
# The paper disagrees with itself on which electrode gave the test stimulation (Methods, the
# control electrode; Figure 3 legend, the perturbation electrode). The Methods come first; the
# other is a variant.
#
# Tolerances are 10% of the reported value, including where the paper prints a standard
# deviation. The attempt recomputes the same trials, and the printed SDs are spreads across
# trials (or over time), as large as the mean in one case, so they would accept almost any value.
# Other tolerances are explained where used.
#
# Left out: remarks on preliminary tests with no result shown (PID control, a block that starts
# at 0 mA, the post-stimulation heart rate as the better baseline).
schema_version: 2
paper: doi:10.1109/tnsre.2026.3663907
claims:
- id: fig4-stimulation-sensitivity
  statement: The calibrated sensitivity of heart rate to low frequency stimulation of the control
    electrode was between 5 and 12 bpm/Hz, with a mean of 9.2 and a standard deviation of 2.5
    bpm/Hz.
  source: Results, Calibration, paragraph 1; Figure 4, top plot
  quote: For the activating stimulation, the sensitivity to stimulation for each rat was measured to
    be between 5–12 bpm/Hz, with a mean of 9.2 bpm/Hz and a standard deviation of 2.5 bpm/Hz.
  expected:
  - quantity: mean sensitivity to stimulation
    value: 9.2
    tolerance: 0.92
    unit: bpm/Hz
  - quantity: standard deviation of the sensitivity to stimulation
    value: 2.5
    tolerance: 0.25
    unit: bpm/Hz
  criterion: Per calibration (Methods, Calibration), heart rate at each 1 Hz step of 50 us biphasic
    stimulation on the control electrode, from 1 Hz up to the frequency that gives the maximum
    drop (30 Hz at most), and a linear fit of heart rate on frequency; the sensitivity is the
    size of its slope. Open details and their readings. The sample is (a) the nine sets, as the
    Methods recalibrate before each set, or (b) the six rats, as the Results say "for each rat",
    with a rat's sets averaged. The fit has (i) a free intercept or (ii) an intercept fixed at
    the heart rate before stimulation, as the Methods say only "a linear fit". How the heart
    rate of a step is read is not stated; it is read as the mean over the step or as its last
    value. Reproduced when, under a reading, the mean and the standard deviation are within
    tolerance and every value lies in 4.5 to 13.2 bpm/Hz (the reported range widened by 10% of
    each bound). Partially reproduced when only the mean and the range hold.
- id: fig4-block-starting-amplitude
  statement: The 10 kHz amplitude at which block began ranged from 0.5 to 3 mA peak-to-peak, with a
    mean of 1.8 and a standard deviation of 0.9 mA peak-to-peak.
  source: Results, Calibration, paragraph 1; Figure 4, middle plot
  quote: This starting amplitude ranged from 0.5 mA peak-to-peak (mA p–p ) to 3 mA p–p , with a mean
    of 1.8 mA p–p and a standard deviation of 0.9 mA p–p .
  expected:
  - quantity: mean block starting amplitude
    value: 1.8
    tolerance: 0.18
    unit: mA peak-to-peak
  - quantity: standard deviation of the block starting amplitude
    value: 0.9
    tolerance: 0.09
    unit: mA peak-to-peak
  criterion: Per calibration (Methods, Calibration), with maximal 30 Hz stimulation on the
    perturbation electrode, the 10 kHz amplitude on the control electrode is raised from 0.1 mA
    in 0.1 mA steps until heart rate begins to rise. The starting amplitude is (a) the smallest
    amplitude that gave any block (Results and Figure 4 legend) or (b) the largest that did not
    block (Methods, "starting block current"), one step lower. The rise that counts as block is
    not defined in the paper; the amplitude the experimenters recorded is used where there is
    one. The sample is the nine sets or the six rats, as in fig4-stimulation-sensitivity.
    Reproduced when, under a reading, the mean and the standard deviation are within tolerance
    and every value lies in 0.45 to 3.3 mA. Partially reproduced when only the mean and the
    range hold.
- id: fig4-block-sensitivity
  statement: The sensitivity of heart rate to block amplitude varied widely, from 14.5 to 160 bpm per
    mA peak-to-peak (mean 64.3, standard deviation 45.0), and was the most varied of the three
    calibration measures.
  source: Results, Calibration, paragraph 1; Figure 4, bottom plot
  quote: For the block sensitivity, the spread was quite large, going from 14.5 bpm/mA p–p all the way
    to 160 bpm/mA p–p , with a mean of 64.3 and standard deviation of 45.0 mA p–p . With such a
    high standard deviation, the block sensitivity was the most varied of the three calibration
    metrics.
  depends_on:
  - fig4-stimulation-sensitivity
  - fig4-block-starting-amplitude
  expected:
  - quantity: mean block sensitivity
    value: 64.3
    tolerance: 6.43
    unit: bpm/mA peak-to-peak
  - quantity: standard deviation of the block sensitivity (printed in mA p-p, read as bpm/mA p-p)
    value: 45.0
    tolerance: 4.5
    unit: bpm/mA peak-to-peak
  criterion: Per calibration, the slope of a linear fit of heart rate on 10 kHz amplitude, from the
    starting block current up to the amplitude at which heart rate is back at its level before
    the perturbation (Methods, Calibration). The sample, the form of the fit and the starting
    amplitude have the readings of fig4-stimulation-sensitivity and
    fig4-block-starting-amplitude; for a fixed intercept, the fit passes through the heart rate
    at the starting block current. "Most varied" is read as the largest standard deviation, the
    measure the sentence names, and also as the largest standard deviation over mean, since the
    three measures have different units. Reproduced when, under a reading, the mean and the
    standard deviation are within tolerance, every value lies in 13.05 to 176 bpm/mA, and block
    sensitivity is the most varied. Partially reproduced when it is the most varied but a number
    is out of tolerance.
- id: calibration-linear-fits
  statement: Linear fits described the calibrations well, with a mean R2 of 0.9860 (0.9743 to 0.9985)
    for stimulation frequency and 0.9523 (0.8307 to 0.9999) for block amplitude.
  source: Results, Calibration, paragraph 2
  quote: For stimulation, the R 2 of the fits had an average of 0.9860 (range 0.9743 to 0.9985); for
    block, the R 2 had a slightly lower average at 0.9523 (range 0.8307 to 0.9999).
  depends_on:
  - fig4-stimulation-sensitivity
  - fig4-block-sensitivity
  expected:
  - quantity: mean R2, stimulation fits
    value: 0.986
    tolerance: 0.0117
  - quantity: mean R2, block fits
    value: 0.9523
    tolerance: 0.0476
  criterion: R2 of the fits of fig4-stimulation-sensitivity and fig4-block-sensitivity, under the same
    readings. R2 cannot exceed 1, so 10% would be too wide; each tolerance is the distance from
    the mean to the nearer end of the reported range. Reproduced when both means are within
    tolerance under a reading; partially reproduced when one is. The smallest and largest R2 are
    reported beside the paper's ranges.
- id: fig3-bidirectional-single-electrode
  statement: Through one control electrode, the controller lowered heart rate with stimulation and
    raised it with 10 kHz block, switching to block when the synthetic vagal tone became too large
    and typically back to stimulation on the ramp down.
  source: Conclusion, paragraph 1 (quote); Figure 3 and its legend
  quote: In this study, we have shown that a single electrode that alternately applies electrical nerve
    stimulation and electrical nerve block can both up- and down-regulate activity on a target
    nerve.
  depends_on:
  - fig5a-no-control-trajectory
  criterion: The paper shows this with one example trial (Figure 3) and the trajectories of Figure 5,
    with no test. Nerve activity is judged by heart rate, the paper's only outcome. For each of
    the 27 controlled trials, from the recorded envelopes of the control electrode (Methods,
    Data Extraction), three things are read. (1) Stimulation (1 to 30 Hz) is applied in the
    first 120 s, before the perturbation, and normalized heart rate falls below 60%. (2) The
    output changes to 10 kHz block during the perturbation (120 to 720 s). (3) It changes back
    to stimulation after that block and before the controller is turned off. How often
    "typically" is, is not stated; it is read as more than half of the trials. The number of
    trials is not stated for (1) and (2) either; the readings are (a) every trial or (b) more
    than half of them. For the raising of heart rate by block, the mean normalized heart rate of
    the controlled trials at the 30 Hz step is above that of the four trials without control
    (Figure 5A). Reproduced when all of these hold under both readings of (1) and (2), or under
    (b) with the choice recorded as an assumption; partially reproduced when stimulation and
    block both occur in one trial but another part fails.
- id: fig5a-no-control-trajectory
  statement: Without the controller, heart rate fell and rose along with the increase and decrease of
    the synthetic vagal tone.
  source: Results, Combined Trials, paragraph 1; Figure 5A
  quote: In the no control trials ( Figure 5A ), a decrease and increase were seen concurrent with the
    increase and decrease of the synthetic vagal tone.
  criterion: The four trials of one preliminary animal, 1 to 30 to 1 Hz on the perturbation electrode
    with no controller, heart rate normalized as in fig5b-gain2-too-slow. The paper gives no
    measure or test. The readings are (a) heart rate at the 30 Hz step is lower than at the
    first 1 Hz step and than at the last 1 Hz step, or (b) the slope of a linear fit of heart
    rate on time is negative over the 5 min ramp up and positive over the 5 min ramp down.
    Reproduced when this holds for the average line and for each of the four trials; partially
    reproduced when it holds for the average line only.
- id: fig5b-gain2-too-slow
  statement: At gain 2 the average heart rate was under 40% for over a third of the trial (298.5 s), a
    sign that the controller was too slow; the averaged line had a mean of 50.75% and a standard
    deviation of 16.98%.
  source: Results, Combined Trials, paragraph 1; Figure 5B
  quote: For the 2x gain controllers ( Figure 5B ), the average is below the setpoint for over a third
    of the duration of the trials (298.5 s under 40%), indicating the controller was too slow
    (averaged line mean = 50.75%, standard deviation = 16.98%).
  expected:
  - quantity: time the averaged gain 2 line is under 40% normalized heart rate
    value: 298.5
    tolerance: 29.85
    unit: s
  - quantity: mean over time of the averaged gain 2 line
    value: 50.75
    tolerance: 5.08
    unit: "% normalized heart rate"
  - quantity: standard deviation over time of the averaged gain 2 line
    value: 16.98
    tolerance: 1.7
    unit: "% normalized heart rate"
  criterion: The nine gain 2 trials, aligned on controller on, 0 to 840 s (Figure 5 legend), averaged
    across trials at each time point; then the time under 40%, the mean and the standard
    deviation of that line over time. Heart rate is normalized per trial (Methods, Data
    Collection) with 0% the lowest heart rate during the 30 Hz test stimulation and 100% the
    resting heart rate after at least 2 min of recovery. Open details and their readings. The
    heart rate is (a) the controller's, from the mean R-R interval over a rolling 2 s window
    (Methods, Controller), or (b) one computed in Spike2 from the ECG, whose smoothing the paper
    does not give, taken here beat by beat. The resting heart rate is (i) the value at the
    moment the controller is turned on, (ii) the mean from 2 min after the test stimulation to
    controller on, or (iii) the value implied by the recorded setpoint, which is halfway between
    0% and 100%. The common sampling interval is not stated; the controller's 0.5 s is used as a
    standard choice. Reproduced when, under a reading, the three values are within tolerance and
    the time under 40% exceeds 280 s (a third of 840 s). Partially reproduced when the time
    exceeds 280 s but a value is out of tolerance.
- id: fig5c-gain5-near-setpoint
  statement: At gain 5 the average heart rate stayed near the 50% setpoint (mean 51.05%, standard
    deviation 9.52%), with a slight spike as the perturbation was turned off at 720 s.
  source: Results, Combined Trials, paragraph 1; Figure 5C
  quote: In the 5x gain controller ( Figure 5C ), the average stays near the setpoint, with a slight
    spike in HR as the perturbation is turned off at 720s (averaged line mean = 51.05%, std. dev. =
    9.52%).
  expected:
  - quantity: mean over time of the averaged gain 5 line
    value: 51.05
    tolerance: 5.1
    unit: "% normalized heart rate"
  - quantity: standard deviation over time of the averaged gain 5 line
    value: 9.52
    tolerance: 0.95
    unit: "% normalized heart rate"
  criterion: The averaged line of the nine gain 5 trials, with the method and readings of
    fig5b-gain2-too-slow. The paper does not define the spike; it is read as a local maximum of
    the averaged line above the setpoint, near 720 s, and its height and time are reported.
    Reproduced when both values are within tolerance under a reading and such a maximum is
    present; partially reproduced when the values hold without it, or when only the mean holds.
- id: fig5d-gain10-near-setpoint-ringing
  statement: At gain 10 the average heart rate stayed near the setpoint (mean 50.60%, standard deviation
    8.02%) and relatively smooth, while individual trials showed substantial ringing and
    oscillations.
  source: Results, Combined Trials, paragraph 1; Figure 5D
  quote: For the 10x gain controller trials ( Figure 5D ), the average remains near the setpoint, however
    substantial ringing and oscillations are seen in individual trials, although the average
    remains relatively smooth (averaged line mean = 50.60%, std. dev. = 8.02%).
  expected:
  - quantity: mean over time of the averaged gain 10 line
    value: 50.6
    tolerance: 5.06
    unit: "% normalized heart rate"
  - quantity: standard deviation over time of the averaged gain 10 line
    value: 8.02
    tolerance: 0.8
    unit: "% normalized heart rate"
  depends_on:
  - fig6-gain10-oscillations
  criterion: The averaged line of the nine gain 10 trials, with the method and readings of
    fig5b-gain2-too-slow. Oscillations in individual trials are judged by the paper's own rule
    (fig6-gain10-oscillations), and "relatively smooth" by applying the same rule to the
    averaged line, which should not meet it. Reproduced when both values are within tolerance
    under a reading, at least one trial oscillates and the averaged line does not. Partially
    reproduced when the oscillation part holds but a value is out of tolerance.
- id: fig6-gain2-slow
  statement: Of the nine gain 2 trials, 8 were categorized as slow and 1 as stable.
  source: Results, Behavior, paragraph 1; Figure 6
  quote: The 2x gain controller had 1 stable trial, and 8 slow ones.
  expected:
  - quantity: gain 2 trials categorized as slow
    value: 8
    tolerance: 0
    unit: trials
  - quantity: gain 2 trials categorized as stable
    value: 1
    tolerance: 0
    unit: trials
  criterion: Each trial is put in one category by the rules of Results, Behavior, on normalized heart
    rate (readings of fig5b-gain2-too-slow) over the 840 s the controller was on (Results, Time
    at Setpoint). Oscillating, heart rate went above and below the 40 to 60% range 5 times; slow,
    outside the range for over half of the trial; stable, no oscillations and inside for more
    than half. Open details and their readings. "Above and below 5 times" is (a) at least five
    pairs of an excursion above 60% followed by one below 40% (the Discussion's "above 60% and
    then below 40% five times in a row"), or (b) at least five successive excursions that
    alternate between the two sides. The start at 100% counts as an excursion above, or does
    not. When a trial meets both the oscillating and the slow rule, the paper gives no order;
    either category is tried first. Counts have no tolerance, as 10% of nine trials is less than
    one trial. Reproduced when both counts match under a reading. Partially reproduced when most
    gain 2 trials are slow but the counts differ.
- id: fig6-gain5-stable
  statement: All nine gain 5 trials were categorized as stable, with no oscillations in any of them.
  source: Results, Behavior, paragraph 1; Figure 6; Discussion, Effect of Gain, paragraph 2
  quote: The 5x gain controller had all 9 trials be stable.
  expected:
    quantity: gain 5 trials categorized as stable
    value: 9
    tolerance: 0
    unit: trials
  criterion: Categories and readings as in fig6-gain2-slow. Reproduced when all nine trials are stable
    under a reading. Partially reproduced when most but not all are stable.
- id: fig6-gain10-oscillations
  statement: Of the nine gain 10 trials, 6 were categorized as stable and 3 as oscillating.
  source: Results, Behavior, paragraph 1; Figure 6
  quote: The 10x gain controller had 6 stable trials, but 3 trials exhibited oscillations.
  expected:
  - quantity: gain 10 trials categorized as stable
    value: 6
    tolerance: 0
    unit: trials
  - quantity: gain 10 trials categorized as oscillating
    value: 3
    tolerance: 0
    unit: trials
  criterion: Categories and readings as in fig6-gain2-slow. Reproduced when both counts match under a
    reading. Partially reproduced when at least one trial oscillates and most are stable but the
    counts differ. The reading that matches should be the same one for the three fig6 claims;
    if it is not, the notes say so.
- id: fig7-time-to-setpoint
  statement: The mean time to reach the 40 to 60% zone shortened with gain, from 54.4 s (SD 50.7) at gain
    2 to 13.4 s (SD 3.9) at gain 5 and 10.0 s (SD 6.3) at gain 10, and was most variable at gain 2.
  source: Results, Time to Setpoint, paragraph 1; Figure 7
  quote: The 2x gain trials predictably took the longest and had the most variance, with a mean and
    standard deviation of 54.4 ± 50.7 seconds. ... The 5x gain controllers had a mean and standard
    deviation of 13.4 ± 3.9 seconds. The 10x gain controller had the shortest average time to reach
    the target region with a mean and standard deviation of 10.0 ± 6.3 seconds.
  expected:
  - quantity: mean time to the zone, gain 2
    value: 54.4
    tolerance: 5.44
    unit: s
  - quantity: standard deviation of the time to the zone, gain 2
    value: 50.7
    tolerance: 5.07
    unit: s
  - quantity: mean time to the zone, gain 5
    value: 13.4
    tolerance: 1.34
    unit: s
  - quantity: standard deviation of the time to the zone, gain 5
    value: 3.9
    tolerance: 0.39
    unit: s
  - quantity: mean time to the zone, gain 10
    value: 10.0
    tolerance: 1.0
    unit: s
  - quantity: standard deviation of the time to the zone, gain 10
    value: 6.3
    tolerance: 0.63
    unit: s
  criterion: Per trial, the time from controller on until normalized heart rate first drops under 60%
    (Results, Time to Setpoint), with the readings of fig5b-gain2-too-slow; mean and standard
    deviation over the nine trials of each gain. Reproduced when all six values are within
    tolerance under a reading. Partially reproduced when the means fall in the order gain 2,
    gain 5, gain 10 and gain 2 has the largest standard deviation, but a value is out of
    tolerance.
- id: fig7-two-gain2-trials-after-perturbation
  statement: Two gain 2 trials did not reach the target zone until after the perturbing stimulation had
    begun.
  source: Results, Time to Setpoint, paragraph 1; Figure 7
  quote: Note that 2 trials with 2x gain controllers did not reach the target zone until after the
    perturbing VNS had begun.
  depends_on:
  - fig7-time-to-setpoint
  expected:
    quantity: gain 2 trials that reach the zone after the perturbation begins
    value: 2
    tolerance: 0
    unit: trials
  criterion: The number of gain 2 trials whose time to the zone (fig7-time-to-setpoint) is later than the
    start of stimulation on the perturbation electrode, 2 min after controller on (Methods, Data
    Collection), taken from the recorded envelope. A count this small has no tolerance.
- id: fig7-gain2-slower-than-5-and-10
  statement: The time to reach the target zone differed significantly between gains 2 and 5 (p = 0.0040)
    and between gains 2 and 10 (p = 0.0011).
  source: Results, Time to Setpoint, paragraph 1; Figure 7
  quote: Wilcoxon tests between each pair of gains revealed significant difference between the 2x and 5x
    gains (p = 0.0040) and the 2x and 10x gains (p = 0.0011)
  statistics:
  - about: time to the zone, gain 2 against gain 5
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.004
    n: 9 trials at each gain
  - about: time to the zone, gain 2 against gain 10
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.0011
    n: 9 trials at each gain
  depends_on:
  - fig7-time-to-setpoint
  criterion: Wilcoxon rank-sum tests on the times of fig7-time-to-setpoint, nine trials against nine, at
    the paper's significance level of 0.005 (Methods, Statistics). The paper names no correction
    beyond that level and does not pair the trials of a set. Sidedness is not stated and is read
    as two-sided. The form of the p-value is not stated; the readings are the normal
    approximation (a) with and (b) without a continuity correction, and (c) the exact
    distribution. Three of the paper's six printed rank-sum p-values (0.0273, 0.0521 and 0.7239,
    fig8-no-significant-differences) are what (a) gives for two untied samples of nine at whole
    values of U (15, 18 and 36), and (b) and (c) do not give them at whole values, so (a) is the
    reading the paper best supports. Reproduced when both tests have p < 0.005 with gain 2
    slower; partially reproduced when one does. The p-values are reported beside the paper's.
- id: fig7-gain5-gain10-similar
  statement: The time to reach the target zone did not differ significantly between gains 5 and 10 (p =
    0.0631).
  source: Results, Time to Setpoint, paragraph 1; Figure 7
  quote: but no significant difference between the 5x and 10x gains (p = 0.0631)
  statistics:
  - about: time to the zone, gain 5 against gain 10
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.0631
    n: 9 trials at each gain
  depends_on:
  - fig7-time-to-setpoint
  criterion: A claim of absence, judged on the paper's test, the rank-sum test of
    fig7-gain2-slower-than-5-and-10 at the 0.005 level (Methods, Statistics), with the normal
    approximation and continuity correction that the printed p-values support. Reproduced when p
    is at or above 0.005, not reproduced when it is below. The difference of the means and of
    the medians is reported either way.
- id: fig8-time-in-zone
  statement: The mean time in the 40 to 60% zone was lowest at gain 2 (355.2 s, SD 183.2, under half of
    the 840 s the controller was on), 544.3 s (SD 120) at gain 5, and highest at gain 10 (555.7 s,
    SD 155.0), with a larger spread at gain 10 than at gain 5.
  source: Results, Time at Setpoint, paragraph 1; Figure 8
  quote: The 2x gain trials spent the least amount of time at the setpoint, with a mean of 355.2 seconds
    and a standard deviation of 183.2 seconds. Note that this average is under half of the time the
    controller was on (840 seconds total). The 5x gain controllers spent on average 544.3 seconds in
    the target zone, with a standard deviation of 120 seconds. The 10x gain controller trials spent
    on average the highest time in the setpoint zone, with a mean of 555.7 seconds, but a
    larger-than-5x standard deviation of 155.0 seconds.
  expected:
  - quantity: mean time in the zone, gain 2
    value: 355.2
    tolerance: 35.52
    unit: s
  - quantity: standard deviation of the time in the zone, gain 2
    value: 183.2
    tolerance: 18.32
    unit: s
  - quantity: mean time in the zone, gain 5
    value: 544.3
    tolerance: 54.43
    unit: s
  - quantity: standard deviation of the time in the zone, gain 5
    value: 120
    tolerance: 12
    unit: s
  - quantity: mean time in the zone, gain 10
    value: 555.7
    tolerance: 55.57
    unit: s
  - quantity: standard deviation of the time in the zone, gain 10
    value: 155.0
    tolerance: 15.5
    unit: s
  criterion: Per trial, the summed time that normalized heart rate is within 40 to 60% while the
    controller is on (840 s), with the readings of fig5b-gain2-too-slow; mean and standard
    deviation over the nine trials of each gain. Reproduced when all six values are within
    tolerance under a reading, the gain 2 mean is lowest and under 420 s, the gain 10 mean is
    highest, and the gain 10 standard deviation exceeds that of gain 5. Partially reproduced
    when the gain 2 mean is lowest and under 420 s but another part fails.
- id: fig8-no-significant-differences
  statement: The time in the target zone did not differ significantly between any two gains (2 against 5,
    p = 0.0273; 2 against 10, p = 0.0521; 5 against 10, p = 0.7239).
  source: Results, Time at Setpoint, paragraph 1; Figure 8
  quote: "Wilcoxon tests between each pair of gains revealed no significant difference between any levels
    (2x-5x: p = 0.0273; 2x-10x: p = 0.0521; 5x-10x: p = 0.7239)."
  statistics:
  - about: time in the zone, gain 2 against gain 5
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.0273
    n: 9 trials at each gain
  - about: time in the zone, gain 2 against gain 10
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.0521
    n: 9 trials at each gain
  - about: time in the zone, gain 5 against gain 10
    test: Wilcoxon rank-sum (Mann-Whitney)
    p: 0.7239
    n: 9 trials at each gain
  depends_on:
  - fig8-time-in-zone
  criterion: A claim of absence, judged on the paper's test, the rank-sum test of
    fig7-gain2-slower-than-5-and-10 on the times of fig8-time-in-zone, at the 0.005 level
    (Methods, Statistics), with the normal approximation and continuity correction that the
    printed p-values support. At that level the paper counts p = 0.0273 as no difference.
    Reproduced when all three tests have p at or above 0.005, not reproduced when any is below.
    The differences of the means are reported either way.
- id: discussion-slow-block-to-stimulation
  statement: Many trials showed a slow response in the transition from block back to stimulation near the
    end of the trial.
  source: Discussion, Calibration Protocol, paragraph 2
  quote: When skipping this region, the delay was substantially reduced; however, many trials still saw a
    slow response transitioning from block to stimulation near the end of the trial.
  depends_on:
  - fig3-bidirectional-single-electrode
  criterion: The paper gives no measure, count or test of a slow transition, and no figure for it. The
    nearest rule it states is that of a slow trial, heart rate outside the 40 to 60% range
    (Results, Behavior). With it, a slow transition is read as normalized heart rate above 60%
    around the change of the control electrode from block to stimulation on the ramp down or
    after it. How long above 60%, and how many trials are "many", are not fixed by the paper.
    The number of trials and the time each spends above 60% there are reported, and an outcome
    rests on an assumption, or the claim is blocked as methods_underspecified.
- id: discussion-onset-no-impact
  statement: The onset response of the KHFAC block did not impact the controller's efficacy at any gain.
  source: Discussion, Study Limitations, paragraph 5
  quote: Interestingly, the onset response did not impact the controller’s efficacy at any gain.
  criterion: A claim of absence for which the paper names no test, measure or threshold, and shows no
    figure. It does not say how an onset response was identified (elsewhere it is a period of
    rapid nerve firing when the waveform starts, Introduction, Nerve Block as a Treatment), nor
    what efficacy was compared with. Heart rate falls with vagal activity, so an onset response
    would show as a drop in heart rate as block starts; heart rate around each start of block can
    be shown by gain. No criterion can be taken from the paper beyond that, and the claim is
    expected to be blocked as methods_underspecified unless a choice can be defended.
E
python tools/claims_check.py claims/bender-2026.yaml paper/10.1109-tnsre.2026.3663907.txt; grep -n -iE "—|\brather\b" claims/bender-2026.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/bender-2026.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
ids={x['id'] for x in c}
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -n -E "^## (Study|Calib|Effect)" paper/*.txt; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bender-2026.yaml` with 20 claims. The quote checker reports 0 problems.

**Text read**
- I read the open access full text from Europe PMC (PMC13021142), including the Methods and figure legends. The paper cites no supplement.
- No PDF was supplied, so I did not see the figures. Claims rest on the text and legends.
- The paper links no analysis code. Its analysis was done in Spike2 and JMP, and its controller in LabVIEW. COSMIIC's public GitHub repositories, checked by name and description only, list hardware and firmware but nothing described as this controller or analysis.
- The SPARC record names a protocols.io protocol that the paper does not cite. I noted it in the file but did not read it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 20 |
| Criterion | 20 |
| Expected values | 13 |
| Statistics | 3 (6 p-values) |

Tolerances are 10% of the reported value, not the printed SDs, because one SD is nearly as large as its mean. The exceptions are trial counts (exact) and the R² means (distance to the nearer end of the reported range).

**Details left open, with the readings named**
- **Heart rate signal:** the controller's 2 s rolling R-R mean, or a Spike2 rate from the ECG.
- **100% resting heart rate:** the value at controller on, the mean from 2 min after the test stimulation, or the value implied by the setpoint.
- **"Above and below this range 5 times":** five high-low pairs, or five alternating excursions, with or without the start at 100%.
- **Trials that are both oscillating and slow:** either category is tried first.
- **Rank-sum p-value:** normal approximation with or without continuity correction, or exact. The printed Figure 8 p-values support the version with correction.
- **Calibration sample and fit:** nine sets or six rats, with a free or fixed intercept, and two ways to read heart rate at each step.
- **Block starting amplitude:** the smallest that blocks (Results), or the largest that does not (Methods).
- **Qualitative wording:** "decrease and increase" and "typically" have named readings. The "slight spike" has a single reading, stated as mine.

The Methods and the Figure 3 legend disagree on which electrode gave the test stimulation. The file follows the Methods and names the other as a variant.

**Missing from the paper**
- **Two Discussion claims:** the slow block-to-stimulation transitions and the lack of impact from the onset response have no measure, test or figure. Their criteria say they may be blocked as `methods_underspecified`.
- **Equations:** the displayed equations are absent from the extracted text, but no criterion needs them.

## End of run

14 turns, 3 minutes, $1.10 at API prices, result: success.
