# speed-2020 · recorder · run 51912572651

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -5; ls -la transcripts/speed-2020; python tools/readme_row.py speed-2020; wc attempts/speed-2020-01.yaml claims/speed-2020.yaml
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e30b7cb6-5154-4c39-8267-f9d374386a71/tool-results/by3aes8j0.txt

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

**Agent calls Bash**

```bash
cat claims/speed-2020.yaml; grep -n -i -B12 -A25 'FIGSHARE:12568577' targets/dandisets.json
```

```
<persisted-output>
Output too large (70.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e30b7cb6-5154-4c39-8267-f9d374386a71/tool-results/bme49gjxt.txt

Preview (first 2KB):
# Claims for Speed, Del Rosario, Mikail & Haider (2020), "Spatial attention enhances network,
# cellular and subthreshold responses in mouse visual cortex", Nature Communications,
# doi:10.1038/s41467-020-14355-4. Tested on FIGSHARE:12568577.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record (PubMed Central, PMC6981183) as supplied under paper/: main
# text, legends and Methods. The supplement was not under paper/. It was fetched on 2026-12-26 from
# the PMC open-access bucket (pmc-oa-opendata, PMC6981183.1): Supplementary Information
# (41467_2020_14355_MOESM1_ESM.pdf, Supplementary Figures 1 to 11; all legends were read, and the
# panels of Supplementary Figures 3, 7, 8 and 10 viewed), the peer review file (MOESM2) and the
# reporting summary (MOESM3). Main Figures 1 to 7 were viewed as images from the same place. Every quote is from the
# main text. The p-values of Supplementary Figures 3 and 5 (0.16, 0.12, 0.31) are printed only in
# the supplement, so the checker finds them only when the supplement's text is given to it as well.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/speed-2020/*report.md
```

**Agent calls Read**

```json
{
 "file_path": "attempts/speed-2020-01.yaml"
}
```

```
1	schema_version: 3
2	id: speed-2020-01
3	datasets:
4	- archive: figshare
5	  id: '12568577'
6	  version: '1'
7	  doi: 10.35092/yhjc.12568577.v1
8	  relation: primary
9	paper: doi:10.1038/s41467-020-14355-4
10	date: '2026-12-26'
11	entry: speed-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1559 more lines not kept]
```

```
<persisted-output>
Output too large (37.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e30b7cb6-5154-4c39-8267-f9d374386a71/tool-results/bwne7uanq.txt

Preview (first 2KB):
The attempt on speed-2020 is finished. Of 50 claims, 17 are reproduced, 4 partially reproduced, 7 not reproduced and 22 blocked. The entry passes its checks and runs from a clean environment. The handover package is built, and I have not verified my own work.

## 1. Outcomes

An asterisk marks an outcome that rests on a stated assumption.

| Claim | Outcome | Main numbers |
|---|---|---|
| fig2ab-pupil-area-stable | reproduced | 0.029 to 0.042, p = 0.32 |
| fig2c-pupil-position-stable | reproduced | 1.58 to 0.14 degrees |
| fig3b-lfp-probe-response-outside-rf | reproduced | −8%, p = 0.61 |
| fig3c-fs-probe-response-inside-rf | reproduced* | +1.26 spikes/s |
| fig3d-rs-probe-response-inside-rf | reproduced* | +0.22 spikes/s |
| fig3e-fs-early-and-late | reproduced* | all four means within tolerance |
| fig3f-rs-early-and-late | reproduced* | all four within tolerance, one by only 0.002 |
| fig3ef-late-greater-than-early | reproduced* | both cell types, p ≤ 2e-4 |
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e30b7cb6-5154-4c39-8267-f9d374386a71/tool-results/by3aes8j0.txt"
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
[... 516 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e30b7cb6-5154-4c39-8267-f9d374386a71/tool-results/bwne7uanq.txt"
}
```

```
1	The attempt on speed-2020 is finished. Of 50 claims, 17 are reproduced, 4 partially reproduced, 7 not reproduced and 22 blocked. The entry passes its checks and runs from a clean environment. The handover package is built, and I have not verified my own work.
2	
3	## 1. Outcomes
4	
5	An asterisk marks an outcome that rests on a stated assumption.
6	
7	| Claim | Outcome | Main numbers |
8	|---|---|---|
9	| fig2ab-pupil-area-stable | reproduced | 0.029 to 0.042, p = 0.32 |
10	| fig2c-pupil-position-stable | reproduced | 1.58 to 0.14 degrees |
11	| fig3b-lfp-probe-response-outside-rf | reproduced | −8%, p = 0.61 |
12	| fig3c-fs-probe-response-inside-rf | reproduced* | +1.26 spikes/s |
13	| fig3d-rs-probe-response-inside-rf | reproduced* | +0.22 spikes/s |
14	| fig3e-fs-early-and-late | reproduced* | all four means within tolerance |
15	| fig3f-rs-early-and-late | reproduced* | all four within tolerance, one by only 0.002 |
16	| fig3ef-late-greater-than-early | reproduced* | both cell types, p ≤ 2e-4 |
17	| fig4-arousal-does-not-explain-enhancement | reproduced* | the peak measure would not reproduce it |
18	| text-noise-correlations-reduced, fig5a, fig5b, fig5c | reproduced (4) | means match, and p matches where a value is printed |
19	| fig6b-l56-low-frequency-power | reproduced | MI −0.12, p = 0.007 |
20	| text-l23-low-frequency-power | reproduced | MI −0.09, p = 0.52 |
[... 402 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 25,130p claims/speed-2020.yaml; python -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('12568577' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print(json.dumps(o,indent=1))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)"; ls transcripts/speed-2020; grep -n 'abstract' -i claims/speed-2020.yaml | head -20; for f in $(ls -t summaries | head -3); do cat summaries/$f; echo; done
```

```
# Data the paper used.
# - Task: head-fixed, stationary mice lick to report a Gabor grating at one of two places, binocular
#   (central 25 degrees either side of the vertical meridian) or monocular (60 to 90 degrees), in
#   alternating blocks of 10 to 25 (about 25) trials at one place. Contrasts 2 to 75% binocular, 7
#   to 90% monocular, combined within a location for the main figures; 20% of trials are blanks (0%
#   contrast). Reward at the first lick in the stimulus window (1 to 1.5 s). A hit is a lick in the
#   window, a miss is no lick or a late lick, a false alarm is a lick on a blank trial.
# - Probes: task-irrelevant vertical bars, 10 degrees wide, 5% contrast from grey, black or white,
#   0.1 s long at 0.3 s intervals, one at a time at one of 16 places, in the intertrial interval.
#   Responses to the three central probes of the receptive field (RF), center and one either side,
#   are combined. Recordings are in monocular V1, so monocular blocks are "detect inside RF" and
#   binocular blocks are "detect outside RF".
# - Recordings: 32-site silicon probes, 21 sessions in 15 male C57BL6J mice during the task; 67 fast
#   spiking (FS, spike width below 0.57 ms) and 225 regular spiking (RS) neurons. Outside the task, 7
#   sessions in 4 mice, 39 FS and 81 RS neurons. Whole-cell recordings of 5 L2/3 neurons in the task.
#   Pupil video at 30 Hz in a subset. Neural analysis uses correct detection trials only.
# - Behavior by contrast, 3 mice, 58 sessions, over 18,000 trials. Optogenetic inactivation of
#   monocular V1, 2 PV-cre x Ai32 mice, 10 days, 1575 trials.
#
# Rules shared by the criteria.
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rln "12568577" targets/ ; grep -rn -A12 "12568577" targets/dandisets.json | cut -c1-600 | head -40; grep -n -B0 "data: \|with_inputs\|depends_on" claims/speed-2020.yaml; grep -n "^- id\|statement" claims/speed-2020.yaml | cut -c1-200; grep -n "(+" -B6 -A6 tools/readme_row.py; grep -n -A6 "criterion: >-" claims/speed-2020.yaml | sed -n '/fig4-/,+1p'; ls -la questions/speed-2020.yaml
```

```
targets/figshare.json
429:  depends_on:
--
520:  depends_on:
--
1034:  data: with_inputs
--
1082:  depends_on:
--
1157:  depends_on:
--
1230:  data: with_inputs
--
1278:  - Open. figs11b-vm-rate-power-law uses only the recordings of Haider et al. 2016, for which the paper names no public deposit. It is left as with_inputs, though none of its test uses this paper's own recordings.
80:- id: fig1b-dprime-increases-with-contrast
81:  statement: Monocular detection sensitivity (d') increases with stimulus contrast.
92:- id: fig1c-v1-inactivation-abolishes-monocular
93:  statement: Optogenetic inhibition of monocular V1 impairs monocular detection sensitivity, from
125:- id: figs1d-binocular-detection-spared
126:  statement: During the same inactivation of monocular V1, binocular detection is reduced but stays
[... 111 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py | head -80; python -c "
import json
d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])"; head -c 1500 targets/dandisets.json; ls targets; grep -L "converted by CatalystNeuro" docs/pilot-notes/*.md | wc -l; grep -n "id: fig4-arousal" -A40 claims/speed-2020.yaml; grep -l "FIGSHARE\|[Ff]igshare" docs/pilot-notes/*.md | head
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 186 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/n.py <<'E'
import textwrap
P=["""Fifteen claims reproduced on the dataset, six partially, seven not reproduced and 20 blocked, 18 for missing data and two, on gamma power, as `methods_underspecified`; the two claims that also use recordings of Haider et al. 2016 (`with_inputs`), `fig7a-vm-predicted-from-lfp` and `figs11b-vm-rate-power-law`, are counted apart, both blocked for missing data. Seventeen outcomes rest on an assumption, most on taking the rows of the spike and noise correlation arrays as the sample of the tests. The first verification round agreed with 47 of the 50 outcomes: it gave `fig4-arousal-does-not-explain-enhancement` and `fig7c-vm-depolarization` as partially reproduced where the record had reproduced, which the author took, and `text-lfp-same-time-constant` as not reproduced where the record had blocked, which the author kept, as the protocol blocks a claim that depends on a blocked one. The second round agreed with all 50, and nothing was proposed after it, so there was no third round. It pins version 1, the only version. The paper, Speed, Del Rosario, Mikail and Haider, "Spatial attention enhances network, cellular and subthreshold responses in mouse visual cortex" (Nature Communications, doi:10.1038/s41467-020-14355-4), records LFP, spikes and membrane potential in V1 of head-fixed mice that detect gratings in blocks at a monocular or a binocular place, and reports that detection improves within a block while responses to stimuli and to task-irrelevant probes inside the receptive field (RF) grow, with lower noise correlations, less low-frequency LFP power and depolarized neurons. The claims were written from the version of record and its supplement; the paper links no code, but the deposit holds the authors' plotting scripts, which were used to choose among readings. The spiking claims inside the RF reproduce (fast spiking (FS) neurons +1.26 spikes/s, regular spiking (RS) neurons +0.22), with FS enhanced by 27.1% and RS by 11.1% against the paper's 32% and 13% (partial). The four noise correlation claims reproduce at zero lag over the file's rows, but at the paper's number of pairs p is below 0.05 in only 3.9 to 8.1% of draws. The fall in low-frequency power reproduces in layers 5/6 (MI -0.119, p = 0.0066); in layer 4 the MI is the printed -0.070 but the two-sided signed-rank test gives p = 0.080, and a one-sided test would reproduce it. Pupil area and position are stable as claimed. The layer 4 LFP response to gratings grows by 19% in the mean of sessions and 61% in the average trace, against the paper's 72%, with no significant change in any of 49 peak windows. The probe LFP claims depend on a window the paper does not give: the growth inside the RF has p = 0.13 from 0 to 0.15 s and would be reproduced in 12 of 49 other windows, and the inside against outside comparison of Figure 7d in 3. The tonic depolarization of 4.94 mV reproduces, but the transient averages 0.50 mV, not 2.2, and only the script's maximum gives 2.33; the 108% larger transient also holds by the script's formula only. FS and RS responses outside the RF fall by small amounts that the paper's test calls significant, though not if the rows are resampled averages. Contrast, V1 inactivation, reaction times, licking, blank trials, spike widths and the other supplementary data are not in the dataset, so those claims are blocked. Round 1 found that the leave-one-out samples of the behaviour tests are not independent and asked to see the authors' scripts; in reply mice became the sample, and printing `Fig1f.m` showed that the first version of the record was wrong to say that the script does not give the printed numbers. Round 2 found sentences the outputs did not support, among them one on the alignment of the spike bins copied to claims it did not fit, which were corrected with each claim's own numbers. One question went to a reader in `questions/speed-2020.yaml`, on the quote of `fig3ef-late-greater-than-early`. The author's attempt took about 30 minutes, and the notebook ran in 20 s at first and 37 s at the end. No final run failed.""",
"""Sessions 1 and 2, 3 and 4, and 5 and 6 of the LFP arrays are the same behavioural session entered twice, it seems from two recording sites, with nothing in the files to say so: in the grating arrays each pair has identical block lengths and single trials correlate at 0.50 to 0.81 with the same trial of the partner, against -0.08 to 0.39 with the next one, so the 19 sessions with data are at most 16 separate ones (critical, raised from major in round 2). In the probe arrays only 5 and 6 correlate. The printed numbers of Figure 1f and of the decision criterion do not compare trials: `Fig1f.m`, run as written, gives them to rounding, except the rise in hits (26.1% against 27%), but it sums over trial positions, so its trials 1 to 3 are mice 1 to 4 and its trials 4 to 6 are mice 4 to 7. Over trial positions, with mice as the sample, hits rise by 6.5%, misses fall by 20.1%, false alarms rise by 30.2% where the paper has a fall of 16%, and d' goes from 1.66 to 1.61; the criterion does fall, from 0.62 to 0.50. The behavioural counts hold 860 trials at every position where the paper has 143 blocks, without saying which sessions they cover, and do not say how many trials were blanks (both major). The dataset is described as all data needed to replicate each main figure, but it has nothing for Figures 1b to 1e, 6a, 7a and 7b or any supplementary figure, its LFP traces are from layer 4 only, and it has no spike times, licks or trial tables (major). The rows of the spike arrays are not described and are not neurons (44 to 60 rows per array, where the paper has 67 FS and 225 RS neurons), and their SD equals the s.e.m. the paper prints, as averages over resampled populations would give (major). The noise correlation arrays have 38 to 66 rows per pair with no pair, neuron or session identifier, and the s.e.m. and p-values of Figure 5 are those over the 3596 to 52574 rows, not the 95, 797 and 608 pairs of the legend (major). Two of the five whole-cell neurons have no detect outside RF responses, so Figures 7c and 7d set five neurons against three (major). Sessions 10 and 11 of the LFP arrays hold only NaN, four grating traces and one probe trace exceed 3000 uV, and no file states units, sampling rates or time bases (all minor). In the paper, the layer 2/3 power p = 0.70, named signed-rank, equals a one-sided sign test (0.696, where the signed-rank test gives 0.52), the pupil area p = 0.10 is that of an unpaired test on paired sessions, the scripts test leave-one-out averages or time points, which the paper does not mention, and the membrane potential SDs of 2.5 and 2.1 mV are 2.30 and 1.82 in the file, on 103 and 150 unpaired values where the text names a signed-rank test. Five questions are put to the paper's authors: which measure, window and sample the LFP tests used; what one row of the spike arrays is; the band, layer and reference of the gamma power; how the behavioural rates and samples were formed and whether Figure 1f was meant to be over trial positions; and the baseline and measure of the membrane potential tests, with why two neurons lack data.""",
"""The author's points on the protocol: a claim that depends on a blocked claim must be blocked even when its criterion can be run; running every reading does not say what to do with a continuous choice such as a peak window, and the paper's only bound for early activity was adopted with a 49-window sweep; step 3 accepts a match under any reading where step 1.6 asks for the best-supported one, which was used for method details; it does not cover a value that matches when its test fails, as for the layer 4 power, and the claims file's rule was followed; it covers code the paper links but not code inside the dataset, which was let choose among readings; nothing covers paper tests run on resampled averages, which were run as written with the p-values flagged; no finding kind fits a file that does not reproduce its own figure, and `other` was used; and the supplement was not under `paper/`, so it was read from the PMC open-access bucket."""]
open('docs/pilot-notes/speed-2020-01.md','w').write('# speed-2020, Speed et al. 2020\n\n'+'\n\n'.join(textwrap.fill(p,79,break_long_words=False,break_on_hyphens=False) for p in P)+'\n')
s="""The paper's main findings on spatial attention in mouse visual cortex hold up only in part in this data. When mice detected stimuli inside the receptive field, fast and regular spiking neurons responded more to probes, noise correlations were lower and neurons showed a tonic depolarization, though the files do not identify single neurons or pairs for the spiking tests. Better detection sensitivity within a block did not reproduce, because the authors' script compares groups of mice, not trials. Growth of the layer 4 LFP response was not significant, and for probes the result depends on a time window the paper does not give. Faster reaction times could not be tested, as they are missing from the dataset."""
print(len(s.split()))
open('summaries/speed-2020-01.md','w').write(s+'\n')
E
python $TMPDIR/n.py; grep -nEi "—|rather|\*\*" docs/pilot-notes/speed-2020-01.md summaries/speed-2020-01.md; wc -w docs/pilot-notes/speed-2020-01.md; git status --short docs summaries attempts claims entries; grep -c "assumed: true" attempts/speed-2020-01.yaml; cat docs/pilot-notes/speed-2020-01.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$PWD" && python - <<'E'
import os
p=os.environ['TMPDIR']+'/n.py'; t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("with no pair, neuron or session identifier, and the s.e.m.","with no pair, neuron or session identifier (major), and the s.e.m.")
r("608 pairs of the legend (major).","608 pairs of the legend.")
r(", though the files do not identify single neurons or pairs for the spiking tests. Better detection sensitivity within a block did not reproduce, because the authors' script compares groups of mice, not trials.",". Better detection sensitivity within a block did not reproduce, most likely because the authors' script compares groups of mice, not trials.")
open(p,'w').write(t)
E
python $TMPDIR/n.py; cat summaries/speed-2020-01.md; grep -n -A3 "session identifier" docs/pilot-notes/speed-2020-01.md; git status --short docs summaries attempts claims entries targets
```

```
106
The paper's main findings on spatial attention in mouse visual cortex hold up only in part in this data. When mice detected stimuli inside the receptive field, fast and regular spiking neurons responded more to probes, noise correlations were lower and neurons showed a tonic depolarization. Better detection sensitivity within a block did not reproduce, most likely because the authors' script compares groups of mice, not trials. Growth of the layer 4 LFP response was not significant, and for probes the result depends on a time window the paper does not give. Faster reaction times could not be tested, as they are missing from the dataset.
81:with no pair, neuron or session identifier (major), and the s.e.m. and p-values
82-of Figure 5 are those over the 3596 to 52574 rows, not the 95, 797 and 608
83-pairs of the legend. Two of the five whole-cell neurons have no detect outside
84-RF responses, so Figures 7c and 7d set five neurons against three (major).
?? docs/pilot-notes/speed-2020-01.md
?? summaries/speed-2020-01.md
```

**Agent**

# speed-2020, Speed et al. 2020

Fifteen claims reproduced on the dataset, six partially, seven not reproduced and 20 blocked, 18 for missing data and two, on gamma power, as `methods_underspecified`; the two claims that also use recordings of Haider et al. 2016 (`with_inputs`), `fig7a-vm-predicted-from-lfp` and `figs11b-vm-rate-power-law`, are counted apart, both blocked for missing data. Seventeen outcomes rest on an assumption, most on taking the rows of the spike and noise correlation arrays as the sample of the tests. The first verification round agreed with 47 of the 50 outcomes: it gave `fig4-arousal-does-not-explain-enhancement` and `fig7c-vm-depolarization` as partially reproduced where the record had reproduced, which the author took, and `text-lfp-same-time-constant` as not reproduced where the record had blocked, which the author kept, as the protocol blocks a claim that depends on a blocked one. The second round agreed with all 50, and nothing was proposed after it, so there was no third round. It pins version 1, the only version. The paper, Speed, Del Rosario, Mikail and Haider, "Spatial attention enhances network, cellular and subthreshold responses in mouse visual cortex" (Nature Communications, doi:10.1038/s41467-020-14355-4), records LFP, spikes and membrane potential in V1 of head-fixed mice that detect gratings in blocks at a monocular or a binocular place, and reports that detection improves within a block while responses to stimuli and to task-irrelevant probes inside the receptive field (RF) grow, with lower noise correlations, less low-frequency LFP power and depolarized neurons. The claims were written from the version of record and its supplement; the paper links no code, but the deposit holds the authors' plotting scripts, which were used to choose among readings. The spiking claims inside the RF reproduce (fast spiking (FS) neurons +1.26 spikes/s, regular spiking (RS) neurons +0.22), with FS enhanced by 27.1% and RS by 11.1% against the paper's 32% and 13% (partial). The four noise correlation claims reproduce at zero lag over the file's rows, but at the paper's number of pairs p is below 0.05 in only 3.9 to 8.1% of draws. The fall in low-frequency power reproduces in layers 5/6 (MI -0.119, p = 0.0066); in layer 4 the MI is the printed -0.070 but the two-sided signed-rank test gives p = 0.080, and a one-sided test would reproduce it. Pupil area and position are stable as claimed. The layer 4 LFP response to gratings grows by 19% in the mean of sessions and 61% in the average trace, against the paper's 72%, with no significant change in any of 49 peak windows. The probe LFP claims depend on a window the paper does not give: the growth inside the RF has p = 0.13 from 0 to 0.15 s and would be reproduced in 12 of 49 other windows, and the inside against outside comparison of Figure 7d in 3. The tonic depolarization of 4.94 mV reproduces, but the transient averages 0.50 mV, not 2.2, and only the script's maximum gives 2.33; the 108% larger transient also holds by the script's formula only. FS and RS responses outside the RF fall by small amounts that the paper's test calls significant, though not if the rows are resampled averages. Contrast, V1 inactivation, reaction times, licking, blank trials, spike widths and the other supplementary data are not in the dataset, so those claims are blocked. Round 1 found that the leave-one-out samples of the behaviour tests are not independent and asked to see the authors' scripts; in reply mice became the sample, and printing `Fig1f.m` showed that the first version of the record was wrong to say that the script does not give the printed numbers. Round 2 found sentences the outputs did not support, among them one on the alignment of the spike bins copied to claims it did not fit, which were corrected with each claim's own numbers. One question went to a reader in `questions/speed-2020.yaml`, on the quote of `fig3ef-late-greater-than-early`. The author's attempt took about 30 minutes, and the notebook ran in 20 s at first and 37 s at the end. No final run failed.

Sessions 1 and 2, 3 and 4, and 5 and 6 of the LFP arrays are the same behavioural session entered twice, it seems from two recording sites, with nothing in the files to say so: in the grating arrays each pair has identical block lengths and single trials correlate at 0.50 to 0.81 with the same trial of the partner, against -0.08 to 0.39 with the next one, so the 19 sessions with data are at most 16 separate ones (critical, raised from major in round 2). In the probe arrays only 5 and 6 correlate. The printed numbers of Figure 1f and of the decision criterion do not compare trials: `Fig1f.m`, run as written, gives them to rounding, except the rise in hits (26.1% against 27%), but it sums over trial positions, so its trials 1 to 3 are mice 1 to 4 and its trials 4 to 6 are mice 4 to 7. Over trial positions, with mice as the sample, hits rise by 6.5%, misses fall by 20.1%, false alarms rise by 30.2% where the paper has a fall of 16%, and d' goes from 1.66 to 1.61; the criterion does fall, from 0.62 to 0.50. The behavioural counts hold 860 trials at every position where the paper has 143 blocks, without saying which sessions they cover, and do not say how many trials were blanks (both major). The dataset is described as all data needed to replicate each main figure, but it has nothing for Figures 1b to 1e, 6a, 7a and 7b or any supplementary figure, its LFP traces are from layer 4 only, and it has no spike times, licks or trial tables (major). The rows of the spike arrays are not described and are not neurons (44 to 60 rows per array, where the paper has 67 FS and 225 RS neurons), and their SD equals the s.e.m. the paper prints, as averages over resampled populations would give (major). The noise correlation arrays have 38 to 66 rows per pair with no pair, neuron or session identifier (major), and the s.e.m. and p-values of Figure 5 are those over the 3596 to 52574 rows, not the 95, 797 and 608 pairs of the legend. Two of the five whole-cell neurons have no detect outside RF responses, so Figures 7c and 7d set five neurons against three (major). Sessions 10 and 11 of the LFP arrays hold only NaN, four grating traces and one probe trace exceed 3000 uV, and no file states units, sampling rates or time bases (all minor). In the paper, the layer 2/3 power p = 0.70, named signed-rank, equals a one-sided sign test (0.696, where the signed-rank test gives 0.52), the pupil area p = 0.10 is that of an unpaired test on paired sessions, the scripts test leave-one-out averages or time points, which the paper does not mention, and the membrane potential SDs of 2.5 and 2.1 mV are 2.30 and 1.82 in the file, on 103 and 150 unpaired values where the text names a signed-rank test. Five questions are put to the paper's authors: which measure, window and sample the LFP tests used; what one row of the spike arrays is; the band, layer and reference of the gamma power; how the behavioural rates and samples were formed and whether Figure 1f was meant to be over trial positions; and the baseline and measure of the membrane potential tests, with why two neurons lack data.

The author's points on the protocol: a claim that depends on a blocked claim must be blocked even when its criterion can be run; running every reading does not say what to do with a continuous choice such as a peak window, and the paper's only bound for early activity was adopted with a 49-window sweep; step 3 accepts a match under any reading where step 1.6 asks for the best-supported one, which was used for method details; it does not cover a value that matches when its test fails, as for the layer 4 power, and the claims file's rule was followed; it covers code the paper links but not code inside the dataset, which was let choose among readings; nothing covers paper tests run on resampled averages, which were run as written with the p-values flagged; no finding kind fits a file that does not reproduce its own figure, and `other` was used; and the supplement was not under `paper/`, so it was read from the PMC open-access bucket.

---

The paper's main findings on spatial attention in mouse visual cortex hold up only in part in this data. When mice detected stimuli inside the receptive field, fast and regular spiking neurons responded more to probes, noise correlations were lower and neurons showed a tonic depolarization. Better detection sensitivity within a block did not reproduce, most likely because the authors' script compares groups of mice, not trials. Growth of the layer 4 LFP response was not significant, and for probes the result depends on a time window the paper does not give. Faster reaction times could not be tested, as they are missing from the dataset.

## End of run

12 turns, 1 minutes, $1.14 at API prices, result: success.
