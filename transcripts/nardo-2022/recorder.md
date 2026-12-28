# nardo-2022 · recorder · run 50761086887

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py nardo-2022; ls transcripts/nardo-2022/; cat attempts/nardo-2022-01.yaml claims/nardo-2022.yaml
```

```
<persisted-output>
Output too large (85.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d76e784-4502-4168-bbcc-40eafff1f0fe/tool-results/bng3nmfob.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/) | [Nardo et al. 2022](https://doi.org/10.3390/s22134886) | 2 | 1 | 7 | 0 | [`nardo-2022`](entries/nardo-2022) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
claims-check-report.md
claims-check.md
[... 49 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d76e784-4502-4168-bbcc-40eafff1f0fe/tool-results/bng3nmfob.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	| [PHYSIONET:semg](https://physionet.org/content/semg/1.0.1/) | [Nardo et al. 2022](https://doi.org/10.3390/s22134886) | 2 | 1 | 7 | 0 | [`nardo-2022`](entries/nardo-2022) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author-revise-3-report.md
13	author-revise-3.md
14	author.md
15	claims-check-report.md
16	claims-check.md
17	claims-report.md
18	claims.md
19	verifier-1-report.md
20	verifier-1.md
[... 777 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d76e784-4502-4168-bbcc-40eafff1f0fe/tool-results/bng3nmfob.txt",
 "offset": 798,
 "limit": 540
}
```

```
798	    reason: Cell 11 (finding-s1-header-1.0.0) shows 3 of 14 labels in 1.0.0 disagree with the values; channel 1 is labelled
799	      LT TIB.A and holds a goniometer, and channels 6 and 7 hold sEMG and the footswitch. The 1.0.0 initial values do
800	      not match the file's first samples, while the 1.0.1 ones do; in 1.0.1, 0 of 14 labels disagree. Critical is right
801	      for 1.0.0, the version the paper cites.
802	    response: No change.
803	- date: '2026-12-21'
804	  kind: agent
805	  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
806	  reviewed: Round 3. The one proposed change of outcome, fig10-min-frequency-variable-in-stance from reproduced to not
807	    reproduced, and the analysis behind it in the executed notebook (cells 69, 72 and 73). Nothing else was reviewed.
808	    Its report is transcripts/nardo-2022/verifier-3-report.md.
809	  results:
810	  - claim: fig10-min-frequency-variable-in-stance
811	    agrees: true
812	    outcome: not_reproduced
813	    reason: The numbers derive from the data (cell 72) - the only pass on each grid is CWT (a), left leg, order grouping,
814	      fmin, all groups kept, 1.935 against 1.920 Hz and 4.029 against 3.904 Hz on the 10 to 1000 Hz grid, and the other
815	      47 on each grid have the swing SD higher. The bootstrap uses std(ddof=1), the same as the table, and its median is
816	      close to the observed difference of 0.015 Hz. The choice was not made to reach the result - it is run on the one
817	      combination that passes, resamples subjects, under all five seeds and on both grids, and without it 47 of 48 and
[... 519 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tools/readme_row.py | head -80; grep -n "^|" README.md | head -3; cat transcripts/nardo-2022/author-report.md; python -c "
import json;d=json.load(open('targets/dandisets.json'))
import sys
items = d if isinstance(d,list) else d.get('dandisets', d)
for x in (items if isinstance(items,list) else items.values()):
  if 'semg' in json.dumps(x).lower() and 'physionet' in json.dumps(x).lower(): print(json.dumps(x,indent=1))
"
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
[... 120 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 '"semg"\|PHYSIONET:semg' targets/dandisets.json | head -40; cd docs/pilot-notes; cat adams-2017-01.md aimon-2019-01.md alasfour-2024-01.md allen-2026-01.md alonso-2020-01.md; head -3 knierim-2000-02.md; ls ../../summaries | head;
```

```
<persisted-output>
Output too large (36.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d76e784-4502-4168-bbcc-40eafff1f0fe/tool-results/bg50j1xja.txt

Preview (first 2KB):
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
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/3d76e784-4502-4168-bbcc-40eafff1f0fe/tool-results/bg50j1xja.txt"
}
```

```
1	# adams-2017, Adams et al. 2017
2	
3	Three claims reproduced on the dataset and seven not reproduced; the four
4	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
5	`with_inputs`) are counted apart, with one reproduced and three not
6	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
7	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
8	`table3-analysis-subset`, that a PD participant with an empty Impact field
9	counts as Mild, and `individual-features-unreliable` and
10	`under-400-words-sufficient`, on the readings and cleaning used where the
11	criterion fixes only the evaluation scheme. The first verification round
12	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
13	the record had not reproduced; the author took it. The second round agreed
14	with all 15, and nothing was proposed after it, so there was no third round.
15	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
16	detection of early Parkinson's Disease using multiple characteristics of
17	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
18	time and latency features from keystrokes that 217 people with and without
19	PD logged at home with the Tappy app, passes them through LDA and an
20	ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 498 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'semg' targets/dandisets.json | head; grep -rn -i 'co-contraction.*wavelet\|"Assessment\|title' transcripts/nardo-2022/*-report.md | head; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md; for f in author-revise-1 author-revise-2 author-revise-3 verifier-1 verifier-2 verifier-3 claims claims-check; do echo "== $f"; wc -w transcripts/nardo-2022/$f-report.md; done
```

```
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.
== author-revise-1
688 transcripts/nardo-2022/author-revise-1-report.md
== author-revise-2
574 transcripts/nardo-2022/author-revise-2-report.md
== author-revise-3
269 transcripts/nardo-2022/author-revise-3-report.md
== verifier-1
1551 transcripts/nardo-2022/verifier-1-report.md
== verifier-2
1624 transcripts/nardo-2022/verifier-2-report.md
== verifier-3
651 transcripts/nardo-2022/verifier-3-report.md
== claims
636 transcripts/nardo-2022/claims-report.md
== claims-check
467 transcripts/nardo-2022/claims-check-report.md
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), len(d)); 
import itertools
print(list(d)[:3] if isinstance(d,dict) else d[:1])"; grep -c physionet targets/dandisets.json; cat transcripts/nardo-2022/author-revise-1-report.md transcripts/nardo-2022/author-revise-2-report.md transcripts/nardo-2022/author-revise-3-report.md
```

```
<class 'dict'> 5
['schema_version', 'generated', 'source']
0
I've revised the attempt against the round-1 report and re-ran the entry with `python tools/entry.py all entries/nardo-2022`. It passed with 0 errors, and every conclusion matches the new numbers. Nothing is committed.

**Outcome changes**
- **fig9-max-frequency-swing-higher: reproduced → partially reproduced**, as the verifier proposed. 39–78% of maximum frequencies sit exactly on the 450 Hz top of the scale grid. On a wider grid (10–1000 Hz) they move to the new top, averaging 826 Hz, which is above the 450 Hz band-pass. So the "peak higher" condition measures the grid, not the signal. Only the "mean higher" condition is measured, and it holds in 28 of 48 combinations.
- **fig10-min-frequency-variable-in-stance: kept as reproduced**, with the verifier's disagreement recorded (it would give not reproduced). On the wider grid the minimum frequency is no longer pinned at the bottom edge, and the same single combination still passes. The criterion counts one passing reading as reproduced. The record says the evidence is weak: 1 of 48 combinations on each grid, the opposite in the other 47.
- **No other outcome changed.**

**What I fixed or added**
- **Double-threshold (DT) reference (problem 1):**
  - The noise level now comes from the band-passed signal, not the denoised one.
  - The first threshold and r0 are set from the signal-to-noise ratio, as the claims header describes Bonato's method.
  - The first round's DT setting is kept as a variant.
  - Active share is now 0.49 for GL and 0.67 for TA, against 0.75 and 0.83 before.
  - A new cell shows activation timing across the gait cycle for every subject: GL is more active in stance and TA in swing in 30 of 30.
  - The comparison claims still fail. CWT finds 44.6% fewer intervals than DT. The early-stance offsets are 369 ms against 68 ms.
- **Simulation (problems 3, 4, 10):**
  - I ran the verifier's amplitude reading of σ, where the signal is cut by a rec
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d)); print({k:(type(v).__name__, len(v) if hasattr(v,'__len__') else v) for k,v in d.items()})"; grep -n -i "minutes\|min \|UTC\|took\|fail" transcripts/nardo-2022/verifier-*-report.md transcripts/nardo-2022/claims*-report.md | head -20
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
{'schema_version': ('int', 1), 'generated': ('str', 25), 'source': ('str', 32), 'counts': ('dict', 5), 'targets': ('list', 374)}
transcripts/nardo-2022/verifier-1-report.md:1:**A. Outcomes** (16 claims, from the claims file)
transcripts/nardo-2022/verifier-1-report.md:3:| Claim | Outcome | Reason |
transcripts/nardo-2022/verifier-1-report.md:20:| fig10-min-frequency-variable-in-stance | not_reproduced | Stance SD exceeds swing SD in 1 of 48 readings, and fmin is pinned near the 20 Hz bottom of the grid (cell 55). |
transcripts/nardo-2022/verifier-1-report.md:29:   - The walking data shows the same failure: DT marks 75–84% of samples active (cell 45).
transcripts/nardo-2022/verifier-1-report.md:32:2. **The frequency measures saturate at the edges of the scale grid** [affects a conclusion]. In `scales_for` (32 scales, 20–450 Hz) and `coscalogram_intervals`, fmin_b averages 20.00 Hz, fmin about 21 Hz, and fmax_b is often exactly 450 Hz. The fig9 and fig10 outcomes are therefore set by the grid limits, and no other scale range is run, so the outcome could change under a different scale choice.
transcripts/nardo-2022/verifier-1-report.md:33:3. **The simulation design was run under one reading only** [affects a conclusion]. In `simulate_muscle` and `simulate_pair`, σ is treated as the SD of the time envelope. The paper says "the variation in σ was achieved according to the desired value of the SNR", which suggests σ is an amplitude parameter. The overlap and duration ranges are also the author's own values. The TD SDs are 3–10 times Table 1's, so all simulation outcomes depend on this one design.
transcripts/nardo-2022/verifier-1-report.md:34:4. **Seed dependence decides two outcomes** [affects a conclusion]. Cells 24 and 30 show that only the claim's seed gives sim-ae-5db-higher 6 of 6 and sim-td-within-5ms 12 of 16. The other four seeds give 4–5 of 6 and 10–11 of 16, which would downgrade both claims. The no
[... 13 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/nardo-2022-01.md",
 "content": "# nardo-2022, Di Nardo et al. 2022\n\nTwo claims reproduced on the dataset, one partially and seven not reproduced;\nthe six simulation claims, tested on signals generated in the notebook as\nMethods 2.2 describes since the paper's own were not deposited (`data:\nelsewhere`), are counted apart, with two reproduced, one partially and three\nnot reproduced. All 16 outcomes rest on an assumption, as the paper links no\ncode and leaves the detector, SNR and simulation settings open, and three\n(`sim-ae-5db-higher`, `sim-ae-decreases-with-snr` and `sim-td-within-5ms`) are\nmarked seed-sensitive. The first verification round agreed with 14 of the 16\noutcomes and gave `fig9-max-frequency-swing-higher` as partially reproduced\nand `fig10-min-frequency-variable-in-stance` as not reproduced where the record\nhad reproduced; the author took the first and kept the second with the\ndisagreement recorded. The second round agreed with 15 and again held that\nfig10 should be not reproduced; the author proposed that change, and a third\nround reviewed that one claim and agreed. It pins version 1.0.1, where the\npaper cites 1.0.0; the signal files are identical in both. The paper, Di\nNardo, Morbidoni, Fioretti and Strazza (Sensors 22(13), 4886), detects\nco-contraction of tibialis anterior (TA) and gastrocnemius lateralis (GL) from\nthe coscalogram of a db4 continuous wavelet transform (CWT), and reports\nperfect detection with small onset and offset errors on simulated sEMG, a\nsignificant SNR gain from wavelet denoising in 30 walking subjects, agreement\nin onset, offset and count with Bonato's double-threshold detector (DT), and\nco-contraction in early stance and late swing with frequency content that\nvaries between phases. The claims were written from the version of record\nwithout its figures; the paper has no supplement and links no code. The\ndenoising SNR rise reproduces in all 54 readings, and co-contraction in early\nstance and late swing (Figure 7) reproduces with little weight, as CWT\nintervals cover about 80% of each stride and the phase ranking rests on\ndifferences under 0.005. Table 2's SNR values are not reproduced in any\nreading, as the SNR estimate is not described. CWT finds 44.6% fewer intervals\nthan DT, and the early-stance offsets differ (369 against 68 ms, p = 4.1e-11),\nwith every DT variant giving the same outcome; the DT reference itself marks TA\nactive in much of mid stance. The fig9 outcome rests on four differences of 0.6\nto 8.9 Hz, and fig10 on one combination that resampling shows to be a tie, both\nwith frequencies on the edges of the scale grid. In the simulation the two\nreadings of sigma give opposite results: under the Gaussian envelope used for\nthe outcomes precision is 79.1% and the error claims hold on the claim's seed,\nand under a rectangular truncation precision is 92.2 to 96.9% and those claims\nfail, so neither reproduces the whole section. Round 1 found the DT\nmiscalibrated (75 to 84% of samples active), the frequency measures set by the\ngrid, the simulation run under one reading of sigma and two outcomes decided by\nthe seed; in reply the DT took its noise level from the band-passed signal, the\nrectangular truncation and a 10 to 1000 Hz grid were run, and seed sensitivity\nwas stated. Round 2 found sentences the outputs did not support, among them\nthat the DT timing was as expected and a raw SNR range, which were corrected,\nand the leg reading averaging both legs was added. One question went to a\nreader in `questions/nardo-2022.yaml`, whether the fig10 sentence means\nvariability within subjects. The author's run took about 40 minutes (05:22 to\nabout 06:00 UTC) and the notebook about 2 minutes at first and 393 s at the\nend. During the first revision physionet.org stopped answering, and the files\nwere read from PhysioNet's S3 bucket and checked against `SHA256SUMS.txt`; in\nthe second one run failed on a dropped connection. The denoising reading that\nthresholds CWT coefficients was not run, as a db4 CWT has no inverse in\nPyWavelets.\n\nRecords S13 and S28 are one recording deposited twice, with the same SHA-256,\nequal headers and the same subject rows, so the dataset holds 30 distinct\nrecordings, not 31, and the paper's subject 28, whose Table 2 SNRs differ from\nsubject 13's, is not in it (critical). In S21 the left-leg channel labels are\nshifted by one channel in both versions, so the channel labelled \"semg LT\nTIB.A\" holds a goniometer and the left GL read by its label is the TA\n(critical). In version 1.0.0 the header of S1 lists the channels in the wrong\norder, which 1.0.1 corrected (critical). The recordings last 2.0 to 5.3 min\n(median 4.26) where the project describes around 5 min, and hold 13,917\nheel-strike-to-heel-strike cycles over both legs against the paper's 16,315\n(14,358 with S28), at a normal cadence of 47 to 61 cycles per minute per leg\n(major). In 1.0.1 RECORDS lists S1 where the record is S01, every channel of\nS01 and S21 is labelled mV, and in every record the footswitch channels are\nlabelled V (or mV) while holding an eight-level code (minor). Four questions\nare put to the paper's authors: the CWT and DT detector settings, how the SNR\nof Table 2 was estimated, the simulation settings and the reading of sigma,\nand which legs, subjects, strides and groupings the walking results use.\n\nThe author's points on the protocol: it says to pin the version the paper\ncites while the prompt pinned 1.0.1, which was followed; `data: elsewhere` and\n`inputs` do not fit a simulation the author generates, which was listed as an\ninput with the paper's DOI; one simulation serves five claims while each claim\ngets its own seed, and the seed of the claim the others depend on was used\nwith five-seed ranges reported; the rule of reproduced under one reading lets\nfig9 and fig10 pass on edge cases across 48 combinations; no finding kind fits\ncounts that differ from the paper's, and `other` was used; the per-subject\nclaim needs Table 2's 120 numbers typed into the notebook despite the rule\nagainst embedded numbers; and it is unclear whether a duplicate the checksum\nlist reveals counts as shown in the files, which was rated critical for the\nverifier to review.\n"
}
```

```
File created successfully at: docs/pilot-notes/nardo-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/nardo-2022-01.md",
 "content": "Most of the paper's main findings on wavelet detection of ankle co-contraction did not hold up in this data. In walking, the CWT method did not match the double-threshold reference: it found 44.6% fewer co-contractions and early-stance offsets about 300 ms later, under detector settings the paper does not give. Denoising raised the SNR of every signal, though Table 2's values were not matched, and co-contraction appeared in early stance and late swing, a result of little weight. On simulated signals, perfect detection and small timing errors never held together under either reading of the unstated simulation design. The stride count fell short because the deposited recordings are shorter, and phase differences in frequency rested on the edges of the scale grid.\n"
}
```

```
File created successfully at: summaries/nardo-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/nardo-2022-01.md; grep -c '—\|rather' summaries/nardo-2022-01.md docs/pilot-notes/nardo-2022-01.md; git status --short
```

```
122 summaries/nardo-2022-01.md
summaries/nardo-2022-01.md:0
docs/pilot-notes/nardo-2022-01.md:0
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
?? docs/pilot-notes/nardo-2022-01.md
?? scripts
?? summaries/nardo-2022-01.md
```

**Agent**

Trimming the summary under 120 words.

**Agent calls Write**

```json
{
 "file_path": "summaries/nardo-2022-01.md",
 "content": "Most of the paper's main findings on wavelet detection of ankle co-contraction did not hold up in this data. In walking, the CWT method did not match the double-threshold reference: it found 44.6% fewer co-contractions and early-stance offsets about 300 ms later, under detector settings the paper does not give. Denoising raised the SNR of every signal, though Table 2's values were not matched, and co-contraction appeared in early stance and late swing, a result of little weight. On simulated signals, perfect detection and small timing errors never held together under either reading of the unstated simulation design. The stride count fell short because the recordings are shorter, and frequency differences between phases rested on the scale grid's edges.\n"
}
```

```
The file summaries/nardo-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/nardo-2022-01.md
```

```
119 summaries/nardo-2022-01.md
```

**Agent**

# nardo-2022, Di Nardo et al. 2022

Two claims reproduced on the dataset, one partially and seven not reproduced;
the six simulation claims, tested on signals generated in the notebook as
Methods 2.2 describes since the paper's own were not deposited (`data:
elsewhere`), are counted apart, with two reproduced, one partially and three
not reproduced. All 16 outcomes rest on an assumption, as the paper links no
code and leaves the detector, SNR and simulation settings open, and three
(`sim-ae-5db-higher`, `sim-ae-decreases-with-snr` and `sim-td-within-5ms`) are
marked seed-sensitive. The first verification round agreed with 14 of the 16
outcomes and gave `fig9-max-frequency-swing-higher` as partially reproduced
and `fig10-min-frequency-variable-in-stance` as not reproduced where the record
had reproduced; the author took the first and kept the second with the
disagreement recorded. The second round agreed with 15 and again held that
fig10 should be not reproduced; the author proposed that change, and a third
round reviewed that one claim and agreed. It pins version 1.0.1, where the
paper cites 1.0.0; the signal files are identical in both. The paper, Di
Nardo, Morbidoni, Fioretti and Strazza (Sensors 22(13), 4886), detects
co-contraction of tibialis anterior (TA) and gastrocnemius lateralis (GL) from
the coscalogram of a db4 continuous wavelet transform (CWT), and reports
perfect detection with small onset and offset errors on simulated sEMG, a
significant SNR gain from wavelet denoising in 30 walking subjects, agreement
in onset, offset and count with Bonato's double-threshold detector (DT), and
co-contraction in early stance and late swing with frequency content that
varies between phases. The claims were written from the version of record
without its figures; the paper has no supplement and links no code. The
denoising SNR rise reproduces in all 54 readings, and co-contraction in early
stance and late swing (Figure 7) reproduces with little weight, as CWT
intervals cover about 80% of each stride and the phase ranking rests on
differences under 0.005. Table 2's SNR values are not reproduced in any
reading, as the SNR estimate is not described. CWT finds 44.6% fewer intervals
than DT, and the early-stance offsets differ (369 against 68 ms, p = 4.1e-11),
with every DT variant giving the same outcome; the DT reference itself marks TA
active in much of mid stance. The fig9 outcome rests on four differences of 0.6
to 8.9 Hz, and fig10 on one combination that resampling shows to be a tie, both
with frequencies on the edges of the scale grid. In the simulation the two
readings of sigma give opposite results: under the Gaussian envelope used for
the outcomes precision is 79.1% and the error claims hold on the claim's seed,
and under a rectangular truncation precision is 92.2 to 96.9% and those claims
fail, so neither reproduces the whole section. Round 1 found the DT
miscalibrated (75 to 84% of samples active), the frequency measures set by the
grid, the simulation run under one reading of sigma and two outcomes decided by
the seed; in reply the DT took its noise level from the band-passed signal, the
rectangular truncation and a 10 to 1000 Hz grid were run, and seed sensitivity
was stated. Round 2 found sentences the outputs did not support, among them
that the DT timing was as expected and a raw SNR range, which were corrected,
and the leg reading averaging both legs was added. One question went to a
reader in `questions/nardo-2022.yaml`, whether the fig10 sentence means
variability within subjects. The author's run took about 40 minutes (05:22 to
about 06:00 UTC) and the notebook about 2 minutes at first and 393 s at the
end. During the first revision physionet.org stopped answering, and the files
were read from PhysioNet's S3 bucket and checked against `SHA256SUMS.txt`; in
the second one run failed on a dropped connection. The denoising reading that
thresholds CWT coefficients was not run, as a db4 CWT has no inverse in
PyWavelets.

Records S13 and S28 are one recording deposited twice, with the same SHA-256,
equal headers and the same subject rows, so the dataset holds 30 distinct
recordings, not 31, and the paper's subject 28, whose Table 2 SNRs differ from
subject 13's, is not in it (critical). In S21 the left-leg channel labels are
shifted by one channel in both versions, so the channel labelled "semg LT
TIB.A" holds a goniometer and the left GL read by its label is the TA
(critical). In version 1.0.0 the header of S1 lists the channels in the wrong
order, which 1.0.1 corrected (critical). The recordings last 2.0 to 5.3 min
(median 4.26) where the project describes around 5 min, and hold 13,917
heel-strike-to-heel-strike cycles over both legs against the paper's 16,315
(14,358 with S28), at a normal cadence of 47 to 61 cycles per minute per leg
(major). In 1.0.1 RECORDS lists S1 where the record is S01, every channel of
S01 and S21 is labelled mV, and in every record the footswitch channels are
labelled V (or mV) while holding an eight-level code (minor). Four questions
are put to the paper's authors: the CWT and DT detector settings, how the SNR
of Table 2 was estimated, the simulation settings and the reading of sigma,
and which legs, subjects, strides and groupings the walking results use.

The author's points on the protocol: it says to pin the version the paper
cites while the prompt pinned 1.0.1, which was followed; `data: elsewhere` and
`inputs` do not fit a simulation the author generates, which was listed as an
input with the paper's DOI; one simulation serves five claims while each claim
gets its own seed, and the seed of the claim the others depend on was used
with five-seed ranges reported; the rule of reproduced under one reading lets
fig9 and fig10 pass on edge cases across 48 combinations; no finding kind fits
counts that differ from the paper's, and `other` was used; the per-subject
claim needs Table 2's 120 numbers typed into the notebook despite the rule
against embedded numbers; and it is unclear whether a duplicate the checksum
list reveals counts as shown in the files, which was rated critical for the
verifier to review.

---

Most of the paper's main findings on wavelet detection of ankle co-contraction did not hold up in this data. In walking, the CWT method did not match the double-threshold reference: it found 44.6% fewer co-contractions and early-stance offsets about 300 ms later, under detector settings the paper does not give. Denoising raised the SNR of every signal, though Table 2's values were not matched, and co-contraction appeared in early stance and late swing, a result of little weight. On simulated signals, perfect detection and small timing errors never held together under either reading of the unstated simulation design. The stride count fell short because the recordings are shorter, and frequency differences between phases rested on the scale grid's edges.

## End of run

15 turns, 1 minutes, $1.01 at API prices, result: success.
