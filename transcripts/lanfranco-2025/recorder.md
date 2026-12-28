# lanfranco-2025 · recorder · run 50745921692

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/lanfranco-2025/; python tools/readme_row.py lanfranco-2025
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
| [OSF:fm96c](https://osf.io/fm96c/) | [Lanfranco et al. 2025](https://doi.org/10.1073/pnas.2503629122) | 19 | 1 | 1 | 14 | [`lanfranco-2025`](entries/lanfranco-2025) |
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 knierim-2000-02; do echo "=== $f"; cat $f.md; done; cd ../..; grep -n -B3 "^| ---\|^|---" README.md | head -20; ls summaries | head; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (38.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f83797d1-cd2a-4c6b-be7f-a9b08cb2433c/tool-results/b2qvxejij.txt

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

**Agent calls Bash**

```bash
cat attempts/lanfranco-2025-01.yaml claims/lanfranco-2025.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (it if isinstance(it,list) else it.values()):
  if 'fm96c' in json.dumps(x): print(json.dumps(x,indent=1))
"
```

```
<persisted-output>
Output too large (107.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f83797d1-cd2a-4c6b-be7f-a9b08cb2433c/tool-results/b5fgfwnw3.txt

Preview (first 2KB):
schema_version: 3
id: lanfranco-2025-01
datasets:
- archive: osf
  id: fm96c
  version: "2025-11-20T00:22:42.583151"
  relation: primary
missing_datasets: []
paper: doi:10.1073/pnas.2503629122
date: 2026-12-21
entry: lanfranco-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 38 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f83797d1-cd2a-4c6b-be7f-a9b08cb2433c/tool-results/b2qvxejij.txt"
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
[... 544 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "| Dataset\|^| ---" README.md | head; cat summaries/adams-2017-01.md summaries/allen-2026-01.md; ls docs/agents/; grep -n -A30 "step 2\|## 2\|pilot-notes" docs/agents/recorder.md | head -120
```

```
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
The paper's main physiological and behavioural findings on squid reared under ocean acidification hold up in this data: chronic exposure raises metabolic rate and blood PCO2 and bicarbonate and lowers ammonia excretion, acutely exposed squid stay high in the arena and hunt longer, exposed squid attack prey less, and flicker fusion frequency is unchanged. The decline of the ERG response at high flicker frequencies did not reproduce on the deposited group means, partly because they are rounded to FFT bins. The optic lobe gene set results match the authors' saved analysis, which could not be rerun here; chronic samples separate on the second principal component only under one reading. Tracks, ERG recordings and seawater chemistry are not deposited.
answer.md
author-again.md
author-answers.md
author-revise-3.md
author-revise.md
author.md
claims-check.md
claims.md
paper-match.md
reconcile.md
recorder.md
verifier-1.md
verifier-2.md
verifier-3.md
3:1. Write the attempt's notes in a new file, `docs/pilot-notes/{attempt}.md`, headed `# {folder}, <first author's surname> et al. <year>` (for a repeat attempt, say so in the heading, as `docs/pilot-notes/knierim-2000-02.md` does). Change no other file but the summary of step 2. Fir
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
head -20 README.md | grep -n "|"; grep -n "def \|print\|cols\|join" tools/readme_row.py | head -40
```

```
3:    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
31:def lead(record: dict) -> str:
38:    return "| " + ", ".join(cells)
41:def claim_kinds(record: dict) -> dict[str, str]:
49:def row(name: str) -> str:
67:    surname = " ".join(w.capitalize() for w in surname.split("-"))
71:            f"| [{surname.capitalize()} et al. {year}](https://doi.org/{doi}) | " + " | ".join(cells)
75:def main() -> int:
79:    print(row(args.paper))
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/readme_row.py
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
[... 60 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f83797d1-cd2a-4c6b-be7f-a9b08cb2433c/tool-results/b5fgfwnw3.txt"
}
```

```
1	schema_version: 3
2	id: lanfranco-2025-01
3	datasets:
4	- archive: osf
5	  id: fm96c
6	  version: "2025-11-20T00:22:42.583151"
7	  relation: primary
8	missing_datasets: []
9	paper: doi:10.1073/pnas.2503629122
10	date: 2026-12-21
11	entry: lanfranco-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 859 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f83797d1-cd2a-4c6b-be7f-a9b08cb2433c/tool-results/b5fgfwnw3.txt",
 "offset": 880,
 "limit": 200
}
```

```
880	    response: No change.
881	  - claim: exp2-dprime-no-interaction
882	    agrees: true
883	    outcome: reproduced
884	    reason: Agrees with the stated outcome; the numbers behind it are unchanged from round 1, and the
885	      text agrees with the printed values.
886	    response: No change.
887	  - claim: exp2-metad-touches
888	    agrees: true
889	    outcome: reproduced
890	    reason: Agrees. Cell 65's F = 4.202 against the printed 4.02 is within tolerance, and 4.02 is probably
891	      a misprint, but the README's "every frequentist test run here gives the printed statistic" and the
892	      summary's "gives the printed statistics" are not true; "within tolerance of" would be accurate.
893	    response: The README and the summary now say that every frequentist test on Experiments 1 and 2 and
894	      Control Experiment 1 gives a statistic within tolerance of the printed one, and name this F and
895	      2.398. Outcome unchanged.
896	  - claim: exp2-metad-asynchrony
897	    agrees: true
898	    outcome: reproduced
899	    reason: 'Agrees. Reported as a claims-file misreading, not corrected: the criterion still says the
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
grep -nE "^- id:|^  (where|source|location|figure|statement|text):" claims/lanfranco-2025.yaml | head -120; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
s=json.dumps(d)
i=s.find('fm96c'); print(s[max(0,i-1500):i+1500])
E
```

```
117:- id: exp1-dprime-increases
118:  statement: In Experiment 1, body ownership sensitivity (d') increases with visuotactile
121:  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile
145:- id: exp1-dprime-above-chance-from-31ms
146:  statement: In Experiment 1, body ownership d' is above zero at 31, 52, 88 and 150 ms of
149:  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile
174:- id: exp1-dprime-chance-at-18ms
175:  statement: In Experiment 1, body ownership d' at 18 ms of asynchrony does not differ from zero
177:  source: Results, The Sense of Body Ownership Is Sensitive to Asynchronies in Visuotactile
188:- id: exp1-metad-increases
189:  statement: In Experiment 1, perceptual awareness sensitivity (meta-d') increases with
192:  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from
215:- id: exp1-metad-above-chance-from-31ms
216:  statement: In Experiment 1, meta-d' is above zero at 31, 52, 88 and 150 ms of asynchrony (at 31
219:  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from
247:- id: exp1-metad-chance-at-18ms
248:  statement: In Experiment 1, meta-d' at 18 ms of asynchrony does not differ from zero (t(31) =
250:  source: Results, Perceptual Awareness Is Sensitive to Body Ownership Discrimination Starting from
261:- id: exp1-table-s2-means
262:  statement: Experiment 1 mean d' at 18, 31, 52, 88 and 150 ms is 0.065, 0.268, 0.449, 0.941 and
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
grep -c "fm96c" targets/dandisets.json; grep -il "fm96c" targets/* ; grep -rn "catalystneuro" targets/*.json | grep -v dandisets.json | head -3
```

```
0
targets/osf.json
targets/crcns.json:37:   "catalystneuro": []
targets/crcns.json:65:   "catalystneuro": []
targets/crcns.json:93:   "catalystneuro": []
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/osf.json'))
for t in d.get('targets',d):
    if 'fm96c' in json.dumps(t): print(json.dumps(t,indent=1))
E
```

```
{
 "id": "fm96c",
 "name": "Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception",
 "url": "https://osf.io/fm96c/",
 "doi": null,
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2025-11-20T00:22:42.583151",
 "published": "2024-12-18",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Renzo C. Lanfranco",
  "H. Henrik Ehrsson"
 ],
 "description": "Conscious awareness refers to the subjective experience of perceiving, thinking, and feeling, along with the ability to report these experiences. These perceptions and thoughts are experienced as bound to an individual self. A fundamental aspect of this self-consciousness is the sense of bodily self\u2014the experience of one's physical presence distinct from the external world, serving as the spatial reference point for conscious perceptions. A key component of the bodily self is the sense of body ownership, the experience of the body as one's own. Research shows that this sense involves integrating signals from different sensory modalities, including vision, touch, and proprioception, into a coherent multisensory percept. However, the relationship between body ownership and conscious awareness remains unclear. To investigate this, we developed a psychophysical paradigm to objectively quantify multisensory integration, conscious awareness, and their relationships within a bodily illusion that manipulates body ownership perception. Using signal-detection analysis, metacognitive computational modelling, and drift\u2012diffusion modelling, we found that conscious awareness reports closely matched the objective discrimination of body ownership. This relationship remained consistent across different levels of multisensory integration and evidence accumulation. A visuotactile control experiment further revealed that this stro
[... 176 more lines not kept]
```

**Agent**

Found the dataset in `targets/osf.json` (it's not in `dandisets.json`); its `catalystneuro` field is empty. Now reading the reports.

**Agent calls Bash**

```bash
cd transcripts/lanfranco-2025; wc -w *-report.md; cat author-report.md
```

```
730 author-report.md
  504 author-revise-1-report.md
  438 author-revise-2-report.md
  575 claims-check-report.md
  592 claims-report.md
 1560 verifier-1-report.md
  920 verifier-2-report.md
 5319 total
I've completed Author steps 1 to 5 for lanfranco-2025 and run the handover. Of the 35 claims, 21 were tested and 14 are blocked. `python tools/entry.py all entries/lanfranco-2025` passes with 0 errors, and the notebook runs in about 27 s. Nothing is committed.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| exp1-dprime-increases, exp1-dprime-above-chance-from-31ms, exp1-dprime-chance-at-18ms | reproduced |
| exp1-metad-increases, exp1-metad-chance-at-18ms | reproduced |
| exp1-metad-above-chance-from-31ms | partially reproduced: the t-tests all hold, but the 52 ms BF+0 is 3.54 against 4.5 ± 0.45 |
| exp1-table-s2-means (10 of 10), exp1-table-s2-mratio (5 of 5) | reproduced |
| exp1-mratio-bayes-anova | not reproduced: BF01 = 1.43 against 6.199 |
| exp1-bias-left, exp1-pas-bias-none | reproduced |
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/lanfranco-2025; for f in author-revise-1-report.md author-revise-2-report.md verifier-2-report.md claims-report.md claims-check-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-revise-1-report.md
I've revised the attempt for every point in the round-1 report. No outcome changed, because the verifier agreed with all 35 (21 tested, 14 blocked). The entry re-ran cleanly with `python tools/entry.py all entries/lanfranco-2025` (0 errors, notebook passes), and the text matches the new numbers. Nothing is committed.

**Outcomes**
- **`exp3-rt-no-asynchrony-effect`** stays blocked, because the post-decision times aren't deposited. The notebook now judges the decision-time half for each sample and reading, both in a new conclusion cell and in the summary:
  - **Between groups:** it holds (p = 0.053, 0.119 and 0.382).
  - **Repeated measures:** it fails, with F(3, 120) = 26.7 and 20.4 and every p below 1e-5. This is the design the printed degrees of freedom fit.
  - **Caveats now stated:** a between-groups design on 31 per group would also give 120, and treating rows 25 to 65 as the paper's 41 is an assumption. Both row subsets give the same verdicts.
- **`exp1-mratio-bayes-anova`** stays not reproduced (BF01 = 1.43 with the stated priors). The added grid over fixed-effect prior scales from 0.3 to 1.5 gives BF01 from 0.796 to 21.77. The paper's 6.199 needs a scale of 0.989, and only scales from 0.951 to 1.024 land within tolerance. The paper states 0.5. The text now says the paper's MATLAB software may use other defaults.

**Added or corrected**
- **Experiment 2 interaction sphericity:** the notebook prints pingouin 0.7.0 and its Mauchly test next to one computed directly. Both give the same W; p is 0.793 and 0.792 for d', 0.836 for meta-d'. So no correction applies.
- **Row alignment:** in 2000 shuffles of the meta-d' rows, none reproduces Table S2's M-ratio standard deviations, while the deposited row order does. The text now says the Experiment 1 d' and meta-d' rows are confirmed aligned, instead of "neither confirm nor refute".
- **Questions for a reader:** I created `questions/lanfranco-2025.yaml` with the two places the verifier say
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,60p transcripts/lanfranco-2025/verifier-1-report.md; ls questions/lanfranco-2025.yaml entries/lanfranco-2025; grep -n "runtime\|seconds\| s\b\|min" entries/lanfranco-2025/README.md | head
```

```
**Verifier report, round 1: Lanfranco et al. (2025), OSF:fm96c**

The claims file holds 35 claims. The notebook tests 21 and marks 14 blocked. Through the OSF API I confirmed the archive holds exactly the 12 files the notebook reads: no components, no other storage, one wiki page, every file at version 1, project modified 2025-11-20T00:22:42.583151. Python lacked the notebook's libraries (numpy, scipy, pandas), so I installed them in a temporary environment. There I checked two helpers on synthetic inputs:
- **`rhi.bf_ttest` (two-sided):** matches an independent integration over g (Rouder 2009) to about 1e-12. The one-sided BF+0 is the same integral over δ>0 doubled, which is correct.
- **`rhi.bf_rm_anova`:** matches a brute-force matrix integration of the Rouder 2012 model (orthonormal sum-to-zero contrasts, random participant effect, flat intercept, Jeffreys prior on σ): 19.29434 against 19.29434.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| exp1-dprime-increases | reproduced | Cell 20: F(4,124)=56.195, partial η²=0.644, p_GG=5.8e-16. |
| exp1-dprime-above-chance-from-31ms | reproduced | Cell 22: at 31 ms t=4.788, d=0.847. All four p<1e-4; BF+0 ranges from 1,194 to 5.5e8. The 31 ms BF+0 of 1,194 is inside the Fig. 2C range. The 52, 88 and 150 ms BF+0 fall below the Fig. 2C ranges, but the criterion only reports these. |
| exp1-dprime-chance-at-18ms | reproduced | Cell 22: t=1.014, p=0.159, d=0.179, BF0+=1.99 (anecdotal support for the null). |
| exp1-metad-increases | reproduced | Cell 24: F=10.004, partial η²=0.244, p_GG=1.6e-5. |
| exp1-metad-above-chance-from-31ms | partially_reproduced | Cell 26: at 31 ms t=2.823, d=0.499, and all four p<0.015. But BF+0 at 52 ms is 3.54, outside 4.5±0.45. The criterion makes this partial. 3.54 is inside the Fig. 2F range of 2.18 to 4.53. |
| exp1-metad-chance-at-18ms | reproduced | Cell 26: t=−0.346, p=0.634, d=−0.061. |
| exp1-table-s2-means | reproduced | Cell 28: all 10 means within tolerance, and the SDs 
[... 53 more lines not kept]
```

**Agent**

Now writing both files.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/lanfranco-2025-01.md",
 "content": "# lanfranco-2025, Lanfranco et al. 2025\n\nNineteen claims reproduced on the dataset, one partially, one not reproduced\nand 14 blocked, all 14 for missing data. No outcome carries `assumed`, though\ntwo rest on assumptions stated in prose: `exp1-mratio-bayes-anova`, on the\nfixed-effect prior scale of 0.5 the paper states, and\n`exp3-rt-no-asynchrony-effect`, on rows 25 to 65 being the 41 participants\nwith post-decision times. The first verification round agreed with all 35\noutcomes, and so did the second; nothing was proposed after it, so there was\nno third round. It pins the project's state of 2025-11-20T00:22:42.583151, with\nall 12 files at version 1. The paper, Lanfranco, Katyal, Hagerdal, Luan, Nos\nand Ehrsson, \"Conscious awareness, sensory integration, and evidence\naccumulation in bodily self-perception\" (PNAS 122), has participants who pass a\nrubber hand illusion test choose which of two rubber hands, one tapped in\nsynchrony with their hidden hand and one at an asynchrony, feels most like\ntheir own, and rate the clarity of that experience on a 3-point Perceptual\nAwareness Scale (PAS). It reports that body ownership sensitivity (d') and\nperceptual awareness sensitivity (meta-d') rise with asynchrony and exceed\nchance from 31 ms (Experiment 1), that awareness efficiency (M-ratio) stays\nconstant, that rotated rubber hands abolish discrimination (Control Experiment\n1), that awareness efficiency is lower for visuotactile simultaneity of wooden\nblocks (Control Experiment 2), that d' and meta-d' rise with the number of\ntouches (Experiment 2), and that HDDM drift rates rise with asynchrony while\nthe v-ratio stays constant (Experiment 3). The claims were written from the\nversion of record and its SI Appendix; the paper's only code link is the\ndataset itself, which holds no code, and the claims check made 10\ncorrections, among them that the Experiment 3 error degrees of freedom of 120\nfit a repeated-measures design on 41. The deposit holds one value per\nparticipant and condition, so the attempt tests the deposited indices as they\nare, and the readings that need trial data (edge correction, the 1/sqrt 2\nscaling, fit padding, pooled trials) could not be run. The Experiment 1 means\nand SDs match Table S2 to the third decimal, and every frequentist test on\nExperiments 1 and 2 and Control Experiment 1 gives a statistic within\ntolerance of the printed one, the largest gaps F = 2.398 against 2.34 and F =\n4.202 against 4.02. `exp1-metad-above-chance-from-31ms` is partial, as its\nt-tests all hold but the 52 ms BF+0 is 3.543 against 4.5 +- 0.45.\n`exp1-mratio-bayes-anova` is not reproduced: with the stated priors (r scale\n0.5 fixed, 1 random) BF01 is 1.430 against the printed 6.199, which only a\nfixed-effect scale from 0.951 to 1.024 gives. The hierarchical M-ratio claims,\nthe HDDM drift and boundary, the v-ratio drift and the seven Control\nExperiment 2 claims are blocked; `exp3-vratio-constant` reproduces on the 40\ndeposited participants under both designs and both directions of the ratio.\n`exp3-rt-no-asynchrony-effect` is blocked as the post-decision times are not\ndeposited, but its decision-time half holds between groups (p = 0.053, 0.119\nand 0.382) and fails under repeated measures (F(3, 120) = 26.7 and 20.4), the\ndesign the printed degrees of freedom fit. Round 1 found that this half was\nrun but left unjudged, that only a prior scale near 1 matches 6.199, that the\ntext understated how well the row order of the d' and meta-d' tables is\nestablished, and that the Experiment 2 interaction sphericity was not shown;\nin reply the decision-time verdicts, a grid of BF01 over fixed-effect scales\n(0.796 to 21.77), a test of 2000 shuffled row orders and the Mauchly tests\nwere added, and two claims-file misreadings went to a reader in\n`questions/lanfranco-2025.yaml`. Round 2 found sentences the outputs did not\nsupport, among them that every frequentist test gives the printed statistic,\nand a check of the Bayes factor helper that no output showed; these were\ncorrected and the check printed, and a third question on the Experiment 3\ndesigns went to a reader. The author's run took about 21 minutes (05:09 to\n05:30 UTC) and the notebook runs in about 27 s; pdftotext and nbconvert were\nmissing from the development environment, so the SI was read with pypdf and\nthe trial runs used nbclient.\n\nThe project holds only aggregated tables, one value per participant and\ncondition, with no trial-level choices, PAS ratings or response times, no\npost-decision response times and no drift or boundary estimates, so the\nhierarchical M-ratio fits, the HDDM and the drift of the v-ratio fit cannot be\nrepeated; seven claims are blocked by this (major). Control Experiment 2, the\nwooden blocks and simultaneity task, is not deposited, and the seven claims\nthat need it are blocked, including the comparison the paper uses to argue\nthat conscious access is specific to body ownership (major). The Data\nAvailability statement says the data \"along with custom code\" are on the\nproject, but it holds only CSV and Word files (minor). There is no README or\ndata dictionary, the one control folder is named \"Control Experiment\" though\nits contents show it is Control Experiment 1, the tables carry no participant\nidentifiers, so rows are matched across files only by position, and the unit\nof the response times and the direction of the v-ratio are not stated\n(minor). The v-ratio table holds 40 participants where the paper reports 41,\nand the paper's own F(3, 156) fits 40 (minor). The deposited exclusion\ncriteria require scores \"1 or greater\" and use control items 5 to 9, where the\npaper requires more than 1 and Q4 to Q9, and they add exclusions for more than\n50 identical 2AFC or PAS responses in a row (minor). In the paper, the\nExperiment 2 meta-d' Greenhouse-Geisser degrees of freedom (2.22, 86.95) read\nas a misprint of 2.02, the touch effect F = 4.02 as a misprint of 4.20, the\nFig. 4C and 4F legends give Bayes factors of 0.327 to 1.38 where the data give\n1008 to 1.7e6, the SI gives 45 participants for Experiment 2 where the main\ntext and the data have 44, and the Experiment 1 ANOVAs are printed uncorrected\nthough Mauchly's test is significant for both. Two questions are put to the\npaper's authors: which prior scale and software gave BF01 = 6.199, and which\nsample and design gave the Experiment 3 response time F(3, 120) = 0.646.\n\nThe author's points on the protocol: several readings the claims file names\nneed trial data and cannot be run, and the deposited indices were tested with\na deviation recorded; it does not say whether a claim with one testable and\none untestable half is blocked or partial, and `exp3-rt-no-asynchrony-effect`\nwas blocked with its decision-time results given; it has no rule for a printed\nstatistic that the stated prior does not give but another prior does, and the\ncriterion was applied as written with the other priors as variants and a\nquestion to the authors; and its clock check does not apply to aggregated\ntables with no time series.\n"
}
```

```
File created successfully at: docs/pilot-notes/lanfranco-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/lanfranco-2025-01.md",
 "content": "The paper's main psychophysical findings hold up in this data, but its claims on awareness efficiency, the wooden-block control and drift diffusion mostly could not be tested. Body ownership sensitivity and perceptual awareness sensitivity rise with visuotactile asynchrony, exceed chance from 31 ms, rise with more touches, and fall to chance with rotated rubber hands. Constant awareness efficiency could not be tested with the hierarchical model, as only per-participant summaries are deposited, and a Bayesian ANOVA on single-subject ratios gave BF01 1.43 against the reported 6.199 under the stated prior. The wooden-block control, which the paper uses to show conscious access is specific to body ownership, is not deposited. The Experiment 3 drift rates need missing trial data, though the constant v-ratio held.\n"
}
```

```
File created successfully at: summaries/lanfranco-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
sed -i 's/rise with more touches, and fall to chance with rotated rubber hands\./and rise with more touches, and ownership sensitivity is at chance with rotated rubber hands./' summaries/lanfranco-2025-01.md; sed -i 's/exceed chance from 31 ms, and rise/exceed chance from 31 ms and rise/' summaries/lanfranco-2025-01.md; wc -w summaries/lanfranco-2025-01.md docs/pilot-notes/lanfranco-2025-01.md; grep -c "—\|rather\|\*\*" summaries/lanfranco-2025-01.md docs/pilot-notes/lanfranco-2025-01.md; git status --short; cat summaries/lanfranco-2025-01.md
```

```
126 summaries/lanfranco-2025-01.md
1153 docs/pilot-notes/lanfranco-2025-01.md
1279 total
summaries/lanfranco-2025-01.md:0
docs/pilot-notes/lanfranco-2025-01.md:0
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
?? docs/pilot-notes/lanfranco-2025-01.md
?? scripts
?? summaries/lanfranco-2025-01.md
The paper's main psychophysical findings hold up in this data, but its claims on awareness efficiency, the wooden-block control and drift diffusion mostly could not be tested. Body ownership sensitivity and perceptual awareness sensitivity rise with visuotactile asynchrony, exceed chance from 31 ms and rise with more touches, and ownership sensitivity is at chance with rotated rubber hands. Constant awareness efficiency could not be tested with the hierarchical model, as only per-participant summaries are deposited, and a Bayesian ANOVA on single-subject ratios gave BF01 1.43 against the reported 6.199 under the stated prior. The wooden-block control, which the paper uses to show conscious access is specific to body ownership, is not deposited. The Experiment 3 drift rates need missing trial data, though the constant v-ratio held.
```

**Agent calls Write**

```json
{
 "file_path": "summaries/lanfranco-2025-01.md",
 "content": "The paper's main psychophysical findings hold up in this data, but most of its claims on awareness efficiency, the wooden-block control and drift diffusion could not be tested. Body ownership sensitivity and perceptual awareness sensitivity rise with visuotactile asynchrony, exceed chance from 31 ms and rise with more touches, and rotated rubber hands leave ownership at chance. Constant awareness efficiency could not be tested with the hierarchical model, as only per-participant summaries are deposited; a Bayesian ANOVA on single-subject ratios gave BF01 1.43 against the reported 6.199 under the stated prior. The wooden-block control, central to the claim that conscious access is specific to body ownership, is not deposited. The drift rates of Experiment 3 need missing trial data.\n"
}
```

```
The file summaries/lanfranco-2025-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/lanfranco-2025-01.md
```

```
119 summaries/lanfranco-2025-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/lanfranco-2025-01.md",
 "old_string": "The drift rates of Experiment 3 need missing trial data.",
 "new_string": "Experiment 3's drift rates need missing trial data."
}
```

```
The file summaries/lanfranco-2025-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files and committed nothing. `targets/dandisets.json` has no entry for OSF:fm96c. I used its entry in `targets/osf.json`, where the `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence. The summary is 117 words.

# lanfranco-2025, Lanfranco et al. 2025

Nineteen claims reproduced on the dataset, one partially, one not reproduced and 14 blocked, all 14 for missing data. No outcome carries `assumed`, though two rest on assumptions stated in prose: `exp1-mratio-bayes-anova`, on the fixed-effect prior scale of 0.5 the paper states, and `exp3-rt-no-asynchrony-effect`, on rows 25 to 65 being the 41 participants with post-decision times. The first verification round agreed with all 35 outcomes, and so did the second; nothing was proposed after it, so there was no third round. It pins the project's state of 2025-11-20T00:22:42.583151, with all 12 files at version 1. The paper, Lanfranco, Katyal, Hagerdal, Luan, Nos and Ehrsson, "Conscious awareness, sensory integration, and evidence accumulation in bodily self-perception" (PNAS 122), has participants who pass a rubber hand illusion test choose which of two rubber hands, one tapped in synchrony with their hidden hand and one at an asynchrony, feels most like their own, and rate the clarity of that experience on a 3-point Perceptual Awareness Scale (PAS). It reports that body ownership sensitivity (d') and perceptual awareness sensitivity (meta-d') rise with asynchrony and exceed chance from 31 ms (Experiment 1), that awareness efficiency (M-ratio) stays constant, that rotated rubber hands abolish discrimination (Control Experiment 1), that awareness efficiency is lower for visuotactile simultaneity of wooden blocks (Control Experiment 2), that d' and meta-d' rise with the number of touches (Experiment 2), and that HDDM drift rates rise with asynchrony while the v-ratio stays constant (Experiment 3). The claims were written from the version of record and its SI Appendix; the paper's only code link is the dataset itself, which holds no code, and the claims check made 10 corrections, among them that the Experiment 3 error degrees of freedom of 120 fit a repeated-measures design on 41. The deposit holds one value per participant and condition, so the attempt tests the deposited indices as they are, and the readings that need trial data (edge correction, the 1/sqrt 2 scaling, fit padding, pooled trials) could not be run. The Experiment 1 means and SDs match Table S2 to the third decimal, and every frequentist test on Experiments 1 and 2 and Control Experiment 1 gives a statistic within tolerance of the printed one, the largest gaps F = 2.398 against 2.34 and F = 4.202 against 4.02. `exp1-metad-above-chance-from-31ms` is partial, as its t-tests all hold but the 52 ms BF+0 is 3.543 against 4.5 +- 0.45. `exp1-mratio-bayes-anova` is not reproduced: with the stated priors (r scale 0.5 fixed, 1 random) BF01 is 1.430 against the printed 6.199, which only a fixed-effect scale from 0.951 to 1.024 gives. The hierarchical M-ratio claims, the HDDM drift and boundary, the v-ratio drift and the seven Control Experiment 2 claims are blocked; `exp3-vratio-constant` reproduces on the 40 deposited participants under both designs and both directions of the ratio. `exp3-rt-no-asynchrony-effect` is blocked as the post-decision times are not deposited, but its decision-time half holds between groups (p = 0.053, 0.119 and 0.382) and fails under repeated measures (F(3, 120) = 26.7 and 20.4), the design the printed degrees of freedom fit. Round 1 found that this half was run but left unjudged, that only a prior scale near 1 matches 6.199, that the text understated how well the row order of the d' and meta-d' tables is established, and that the Experiment 2 interaction sphericity was not shown; in reply the decision-time verdicts, a grid of BF01 over fixed-effect scales (0.796 to 21.77), a test of 2000 shuffled row orders and the Mauchly tests were added, and two claims-file misreadings went to a reader in `questions/lanfranco-2025.yaml`. Round 2 found sentences the outputs did not support, among them that every frequentist test gives the printed statistic, and a check of the Bayes factor helper that no output showed; these were corrected and the check printed, and a third question on the Experiment 3 designs went to a reader. The author's run took about 21 minutes (05:09 to 05:30 UTC) and the notebook runs in about 27 s; pdftotext and nbconvert were missing from the development environment, so the SI was read with pypdf and the trial runs used nbclient.

The project holds only aggregated tables, one value per participant and condition, with no trial-level choices, PAS ratings or response times, no post-decision response times and no drift or boundary estimates, so the hierarchical M-ratio fits, the HDDM and the drift of the v-ratio fit cannot be repeated; seven claims are blocked by this (major). Control Experiment 2, the wooden blocks and simultaneity task, is not deposited, and the seven claims that need it are blocked, including the comparison the paper uses to argue that conscious access is specific to body ownership (major). The Data Availability statement says the data "along with custom code" are on the project, but it holds only CSV and Word files (minor). There is no README or data dictionary, the one control folder is named "Control Experiment" though its contents show it is Control Experiment 1, the tables carry no participant identifiers, so rows are matched across files only by position, and the unit of the response times and the direction of the v-ratio are not stated (minor). The v-ratio table holds 40 participants where the paper reports 41, and the paper's own F(3, 156) fits 40 (minor). The deposited exclusion criteria require scores "1 or greater" and use control items 5 to 9, where the paper requires more than 1 and Q4 to Q9, and they add exclusions for more than 50 identical 2AFC or PAS responses in a row (minor). In the paper, the Experiment 2 meta-d' Greenhouse-Geisser degrees of freedom (2.22, 86.95) read as a misprint of 2.02, the touch effect F = 4.02 as a misprint of 4.20, the Fig. 4C and 4F legends give Bayes factors of 0.327 to 1.38 where the data give 1008 to 1.7e6, the SI gives 45 participants for Experiment 2 where the main text and the data have 44, and the Experiment 1 ANOVAs are printed uncorrected though Mauchly's test is significant for both. Two questions are put to the paper's authors: which prior scale and software gave BF01 = 6.199, and which sample and design gave the Experiment 3 response time F(3, 120) = 0.646.

The author's points on the protocol: several readings the claims file names need trial data and cannot be run, and the deposited indices were tested with a deviation recorded; it does not say whether a claim with one testable and one untestable half is blocked or partial, and `exp3-rt-no-asynchrony-effect` was blocked with its decision-time results given; it has no rule for a printed statistic that the stated prior does not give but another prior does, and the criterion was applied as written with the other priors as variants and a question to the authors; and its clock check does not apply to aggregated tables with no time series.

---

The paper's main psychophysical findings hold up in this data, but most of its claims on awareness efficiency, the wooden-block control and drift diffusion could not be tested. Body ownership sensitivity and perceptual awareness sensitivity rise with visuotactile asynchrony, exceed chance from 31 ms and rise with more touches, and rotated rubber hands leave ownership at chance. Constant awareness efficiency could not be tested with the hierarchical model, as only per-participant summaries are deposited; a Bayesian ANOVA on single-subject ratios gave BF01 1.43 against the reported 6.199 under the stated prior. The wooden-block control, central to the claim that conscious access is specific to body ownership, is not deposited. Experiment 3's drift rates need missing trial data.

## End of run

22 turns, 2 minutes, $1.19 at API prices, result: success.
