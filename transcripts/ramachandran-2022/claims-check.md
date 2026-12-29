# ramachandran-2022 · claims-check · run 48157254433

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i rama; python tools/claims_check.py claims/ramachandran-2022.yaml paper/ramachandran-2022.txt; cat claims/ramachandran-2022.yaml; grep -n -A60 '"Reader"\|## Reader\|Reader' docs/protocol.md | head -150
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  ls paper/ | grep -i -E 'rama|000173'; ls paper | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/ramachandran-2022.yaml"
}
```

```
1	# Claims for Ramachandran, Niu, Yu & He (2022) on dandiset 000173.
2	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
3	# protocol as stated in docs/protocol.md.
4	# Source: the author manuscript as served by PubMed Central (PMC9514023), full text flattened from
5	# JATS: Abstract, Introduction, Methods, Results, Discussion, Conclusions and figure legends. No
6	# PDF was supplied, so the figures themselves (the neuron and pair counts printed under each
7	# violin in Figures 3B, 4A and 5B to 5D, the layer depths of Figure 1B, the bars of Figure 4B)
8	# were not read. The paper cites no supplement. It links no analysis code ("custom code in
9	# MATLAB (R2019a)", Methods, Electrophysiological Preprocessing and Analysis), so no code was read.
10	# Its Data availability statement says only that the data will be made public; the dandiset
11	# description names this paper.
12	#
13	# Data the paper used, as it reports them (Methods, Setup and Experimental Design). Thirty adult
14	# male Wistar rats under isoflurane (2% during recording). A 32-channel single-shank
15	# three-column probe (A1x32-Poly3-10mm-50-177) in S1HL, inserted at 30 degrees. Peripheral
16	# electrical stimulation (TENS, 65 us pulses, 5 to 11 mA) of the right hind limb once every 5 s;
17	# stimulus onsets taken from the artifact on needle EMG electrodes. Each session is 30 min of
18	# peripheral stimulation (about 360 trials), 5 min of ultrasound, then 60 min of peripheral
19	# stimulation (about 720 trials). Ultrasound f0 0.5 MHz, PRF 3 kHz, tone burst 200 us, total duty
20	# cycle 36%, 114 kPa peak-to-peak through the skull, delivered at an SRF of 10, 50, 75, 100 or
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/ramachandran-2022.yaml paper/10.1088-1741-2552-ac889f.txt; wc -c paper/10.1088-1741-2552-ac889f.txt; grep -n -i 'reader' docs/protocol.md | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 170
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 150 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1088-1741-2552-ac889f.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1,112p tools/claims_check.py; ls claims | head; grep -l "^checks:" claims/*.yaml | head -3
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

[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A12 "^checks:" claims/adams-2017.yaml | head -30
```

```
423:checks:
424-- date: 2026-12-03
425-  kind: agent
426-  model: claude-opus-5-5
427-  ready: true
428-  changes:
429-  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
430-  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
431-  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
432-  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
433-  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
434-  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
435-  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
```

**Agent**

The checker reports 0 problems. Reading against the paper turned up a few things to fix. Editing now.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "    sessions, the PSTH of each unit (10 ms bins, standard choice) averaged over units, baseline\n    from the 0.5 s before the stimulus.",
 "new_string": "    sessions, the PSTH of each unit averaged over units, baseline from the 0.5 s before the\n    stimulus. The bin width is not given and can change whether a quiet period shows; 5, 10 and\n    20 ms are each run."
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "  quote: In sham sessions, either no change or a decrease in response was observed. Decreases were\n    not isolated to any single animal or recording session\n  criterion: The paper gives no test for this. Reproduced when, under one reading of U1/U2, the\n    sham group's mean and median response change are at or below 0 and the neurons with a\n    decrease below the sham 1st percentile come from more than one session. The number of sham\n    sessions holding such neurons is reported.",
 "new_string": "  quote: In sham sessions, either no change or a decrease in response was observed. Decreases were\n    not isolated to any single animal or recording session ... instead existed as outlier neurons\n    present in several of the recordings alongside a majority of neurons responding with no\n    significant change\n  criterion: The paper gives no test for this and does not define an outlier neuron. O1, below the\n    sham 1st percentile (the end of the violin, Figure 3B legend); O2, below the sham first\n    quartile minus 1.5 times the interquartile range (the box of Figure 3B, standard box-plot\n    rule). Reproduced when, under one reading of U1/U2 and O1/O2, the sham group's mean response\n    change is at or below 0 and the outlier neurons with a decrease come from more than one\n    session. The sham median, and the number of sham sessions holding outlier neurons, are\n    reported. The paper does not define a significant change for one neuron, so the majority\n    with no significant change is not judged; the fraction of sham neurons with a change under\n    readings F1 and F2 of large-correlation-change-with-firing-change is reported."
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "  - quantity: typical duration of the increase\n    value: 15\n    tolerance: 7\n    unit: min\n  criterion: The range 10 to 20 min widened by 10% of each bound gives 9 to 22 min, written as 15\n    plus or minus 7.",
 "new_string": "  - quantity: typical duration of the increase\n    value: 15.5\n    tolerance: 6.5\n    unit: min\n  criterion: The range 10 to 20 min widened by 10% of each bound gives 9 to 22 min, written as 15.5\n    plus or minus 6.5."
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "  criterion: The header's correlation and group tests. Reproduced when, under one reading, 100 Hz\n    has the highest mean and median change and differs from each of the six other groups at\n    corrected p < 0.05. Partially reproduced when it differs from four or five of them and has\n    the highest mean.",
 "new_string": "  criterion: The header's correlation and group tests. \"Higher\" is read as (a) a higher mean or (b)\n    a higher median pair change. Reproduced when, under one reading, 100 Hz is higher than each\n    of the six other groups and differs from each at corrected p < 0.05. Partially reproduced\n    when this holds for four or five of them."
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "    5-min baseline bins), pooled over the sessions of each SRF. Reproduced when, under one",
 "new_string": "    5-min baseline bins). The paper does not say how sessions are combined; P1, pairs pooled over\n    the sessions of each SRF; P2, the mean over sessions of each session's positive and negative\n    fractions. Reproduced when, under one"
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "  criterion: The header's significant correlation change. Reproduced when, under one reading, in\n    each of the seven conditions more than half of the sessions have at least one significant\n    positive and one significant negative pair change. Partially reproduced when this holds in\n    five or six conditions. The same count with any nonzero change is shown as a variant.",
 "new_string": "  criterion: The sentence comes before the paper turns to significant changes (\"To look further\n    into this, we investigated those correlation changes appeared to be significant\"), so the\n    changes are read as (a) the header's significant correlation changes or (b) all pair\n    changes, any nonzero change counting. Reading (b) is close to certain to hold and tests\n    little; both are shown. Reproduced when, under one reading, in each of the seven conditions\n    more than half of the sessions have at least one positive and one negative pair change.\n    Partially reproduced when this holds in five or six conditions."
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "  - quantity: duration of the shorter-lived changes\n    value: 15\n    tolerance: 7\n    unit: min",
 "new_string": "  - quantity: duration of the shorter-lived changes\n    value: 15.5\n    tolerance: 6.5\n    unit: min"
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ramachandran-2022.yaml",
 "old_string": "    paper does not say when a change has ended; it has ended at the first post-ultrasound bin\n    whose mean is back within the mean plus or minus SD of the pre-ultrasound bins of the same\n    group. Reproduced",
 "new_string": "    paper does not say when a change has ended; it has ended at the first post-ultrasound bin\n    whose mean is (E1) back within the mean plus or minus SD of the pre-ultrasound bins of the\n    same group, or (E2) back to or past the mean of those bins. Reproduced"
}
```

```
The file claims/ramachandran-2022.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/ramachandran-2022.yaml <<'EOF'
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - fig3a-psth-shape. The 10 ms bin was called a standard choice, but the bin width can change whether the quiet period and the second wave show; the Methods give none, so 5, 10 and 20 ms are now each run.
  - fig3b-sham-no-increase. The quote stopped before the outlier neurons and the majority with no change that the statement rests on; extended with "..." (Results, Spiking Response, paragraph 1). The median at or below 0 was required, which is more than "no change or a decrease" says; it is now reported. The 1st-percentile outlier rule was the only reading of an undefined term; added O2, the box-plot rule on the quartiles of the Figure 3B legend. The majority with no significant change is named as not judged, as the paper does not define a significant change for one neuron.
  - fig3c-increase-duration and fig4ce-correlation-duration. Expected 15 plus or minus 7 min gives 8 to 22 min, not the 9 to 22 min that the protocol's widening of 10 to 20 min gives; now 15.5 plus or minus 6.5.
  - fig4ce-correlation-duration. When a change has ended is open and could change the outcome, but only one rule was given; added E2 (back to the pre-ultrasound mean), as fig3c-increase-duration does.
  - fig4a-100hz-highest. Required both the highest mean and the highest median, more than "significantly higher than all other conditions" says; now a higher mean or a higher median, as two readings, with the significance against each group.
  - fig4b-significant-change-ratio. Pooling pairs over sessions was used without saying the paper leaves it open (Figure 4B legend gives only "ratio of positive and negative correlation changes at each SRF"); added P1 pooled pairs and P2 mean of session fractions.
  - fig4-mixed-changes. The sentence comes before the paper defines significant changes ("To look further into this, we investigated those correlation changes appeared to be significant"), so all pair changes are a reading of the paper, not only a variant; now readings (a) significant and (b) all changes, with the note that (b) tests little.
  - Open, large-correlation-change-with-firing-change. The paper never defines a significant firing response change for a neuron; F1 and F2 are analogies to the paper's correlation threshold and Figure 4A line, not readings the text states. Left as they are; an outcome on them rests on an assumption.
  - Open, header. The significance level after Bonferroni correction, the Bonferroni family (B1, B2), the layer boundaries of Figure 1B (no PDF supplied) and the conflict between "the thirty sessions analyzed" and the 60 ultrasound and 30 sham sessions of the Methods are not settled by the text.
  - Not added. Two Discussion remarks have no claim (more and larger decreases in sham than in ultrasound sessions; neurons with correlation increases and decreases both showed excitation). Both are side observations without a test, and the main findings all have claims.
EOF
python tools/claims_check.py claims/ramachandran-2022.yaml paper/10.1088-1741-2552-ac889f.txt; grep -n -E '^\s+[a-z_]+: [^"].*[^"]: ' claims/ramachandran-2022.yaml | head; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker passes after my edits: `claims/ramachandran-2022.yaml: 23 claims, 23 quotes, 9 statistical values, 0 problems`. The prompt's path `paper/<text>.txt` didn't exist; the paper is at `paper/10.1088-1741-2552-ac889f.txt`.

**Changes, by claim**
- **fig3a-psth-shape:** the 10 ms bin was called a standard choice that can't affect the result. The paper gives no bin width, and the width can change whether the quiet period shows, so 5, 10 and 20 ms are now each run.
- **fig3b-sham-no-increase:**
  - I extended the quote with "..." to cover the outlier neurons and the majority with no change, which the statement relies on.
  - I dropped the requirement that the median be at or below 0, since the paper doesn't say that much; the median is now reported.
  - The paper doesn't define an outlier. Besides the 1st-percentile rule, I added a second reading, the standard box-plot rule on the Figure 3B quartiles.
  - "Majority with no significant change" is now marked as not judged, because the paper never defines a significant change for one neuron.
- **fig3c-increase-duration and fig4ce-correlation-duration:** the expected 15 ± 7 min gave 8 to 22 min. Widening 10 to 20 min by 10% of each bound gives 9 to 22, so the value is now 15.5 ± 6.5.
- **fig4ce-correlation-duration:** the paper doesn't say when a change ends, and the claim gave only one rule. I added a second, "back to the pre-ultrasound mean", matching fig3c.
- **fig4a-100hz-highest:** the claim required both the highest mean and the highest median, which is more than "significantly higher" says. It now accepts a higher mean or a higher median.
- **fig4b-significant-change-ratio:** the paper doesn't say how sessions were combined. Both readings are now named: pairs pooled over sessions, or the mean of per-session fractions.
- **fig4-mixed-changes:** the paper's sentence comes before it defines significant changes. So "all pair changes" is a valid reading, not just a variant. Both are now readings, with a note that this one tests little.

**Still open** (recorded under `checks`)
- **large-correlation-change-with-firing-change:** the paper never defines a significant firing change for a neuron. Its two readings are analogies to other thresholds in the paper, so any result there rests on an assumption.
- **Shared methods (file header):** the text doesn't settle these:
  - the significance level;
  - which comparisons the Bonferroni correction covers;
  - the Figure 1B layer boundaries (no PDF was supplied);
  - the conflict between "thirty sessions analyzed" and the 60 ultrasound plus 30 sham sessions in the Methods.
- **No claim added:** two side remarks in the Discussion have no test behind them. One is that sham shows more and larger decreases; the other is that neurons whose correlation rose and neurons whose correlation fell both showed excitation.

Every main finding has a claim, and all of them come from this paper.

**Ready:** yes. The checks entry has `ready: true`. The file is not committed.

## End of run

18 turns, 2 minutes, $0.87 at API prices, result: success.
