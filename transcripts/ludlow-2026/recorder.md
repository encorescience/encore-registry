# ludlow-2026 · recorder · run 48611187047

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/ludlow-2026/; python tools/readme_row.py ludlow-2026; grep -n -B2 -A12 '001851' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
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
| [001851](https://dandiarchive.org/dandiset/001851) | [Ludlow et al. 2026](https://doi.org/10.7554/elife.112125) | 7 | 9 | 2 | 0 | [`ludlow-2026`](entries/ludlow-2026) |
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9370,9385p targets/dandisets.json; grep -m3 -n '^| Dandiset\|^|---' README.md; for f in docs/pilot-notes/{adams-2017-01,alasfour-2024-01,allen-2026-01,alonso-2020-01,alvarez-estevez-2022-01}.md; do echo "=== $f"; cat $f; done; cat docs/pilot-notes/knierim-2000-02.md | head -3; ls summaries | head -3; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (35.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/bqdml3eur.txt

Preview (first 2KB):
    "optogenetic approach",
    "behavioral approach"
   ],
   "papers": [
    {
     "doi": "10.7554/elife.112125",
     "title": "A multi-muscular, redundant strategy for free-flight roll stability",
     "relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
[... 26 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/bqdml3eur.txt"
}
```

```
1	    "optogenetic approach",
2	    "behavioral approach"
3	   ],
4	   "papers": [
5	    {
6	     "doi": "10.7554/elife.112125",
7	     "title": "A multi-muscular, redundant strategy for free-flight roll stability",
8	     "relation": "IsDescribedBy",
9	     "resource_type": null,
10	     "preprint": false,
11	     "source": "description"
12	    }
13	   ],
14	   "catalystneuro": []
15	  },
16	  {
17	=== docs/pilot-notes/adams-2017-01.md
18	# adams-2017, Adams et al. 2017
19	
20	Three claims reproduced on the dataset and seven not reproduced; the four
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m2 -B3 'Dandiset' README.md | head; cat tools/readme_row.py | head -60; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md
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
[... 42 more lines not kept]
```

**Agent**

So 7 reproduced, 9 partially, 2 not, 0 blocked. Now the sources.

**Agent calls Bash**

```bash
cat attempts/ludlow-2026-01.yaml; echo =====; cat claims/ludlow-2026.yaml
```

```
<persisted-output>
Output too large (89.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/b3agz2adm.txt

Preview (first 2KB):
schema_version: 3
id: ludlow-2026-01
datasets:
- archive: dandi
  id: "001851"
  version: 0.260521.0237
  doi: 10.48324/dandi.001851/0.260521.0237
  relation: primary
paper: doi:10.7554/elife.112125
date: 2026-12-10
entry: ludlow-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 28 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/b3agz2adm.txt"
}
```

```
1	schema_version: 3
2	id: ludlow-2026-01
3	datasets:
4	- archive: dandi
5	  id: "001851"
6	  version: 0.260521.0237
7	  doi: 10.48324/dandi.001851/0.260521.0237
8	  relation: primary
9	paper: doi:10.7554/elife.112125
10	date: 2026-12-10
11	entry: ludlow-2026
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 743 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/b3agz2adm.txt",
 "offset": 764,
 "limit": 160
}
```

```
764	      O1b with O3(b) finds no difference (omnibus 0.093 and 0.063), so the outcome rests on the reading, and the
765	      missing b3 activation caps it at partial. The assumption is stated. It is reasonable only on a broad reading
766	      of "readings" that counts O1 as one; if only O3 and the control readings are counted, O1a finds a difference
767	      under both O3 readings, which by fig1n's rule would be not_reproduced. The README's "i1 only" misstates the
768	      basis, as under that reading i2 inhibition also shows no difference.
769	    response: The notes now state the verifier's caveat on what counts as a reading, and the summary lists the
770	      outcome among those that rest on an assumption. The README row now gives the basis as in the summary.
771	      Outcome unchanged.
772	  - claim: fig2jk-two-functional-groups
773	    agrees: true
774	    outcome: partially_reproduced
775	    reason: Agrees (cell 46).
776	    response: No change.
777	  - claim: fig3de-stroke-amplitude-little-roll-torque
778	    agrees: true
779	    outcome: reproduced
780	    reason: Agrees (cells 52 and 53).
781	    response: No change.
782	  - claim: fig3f-upper-wing-pitch-drives-roll-torque
783	    agrees: true
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
wc -l transcripts/ludlow-2026/*-report.md
```

```
62 transcripts/ludlow-2026/author-report.md
   29 transcripts/ludlow-2026/author-revise-1-report.md
   28 transcripts/ludlow-2026/author-revise-2-report.md
   23 transcripts/ludlow-2026/claims-check-report.md
   37 transcripts/ludlow-2026/claims-report.md
   69 transcripts/ludlow-2026/verifier-1-report.md
   97 transcripts/ludlow-2026/verifier-2-report.md
  345 total
```

**Agent calls Bash**

```bash
cd transcripts/ludlow-2026; cat author-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md verifier-2-report.md
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/bvlggy6di.txt

Preview (first 2KB):
I finished steps 1 to 6 of the Author section, ending with the handover. The entry checks with 0 errors and the notebook runs cleanly from a fresh environment in about 11 minutes. Nothing is committed.

The dataset is pinned to version 0.260521.0237. The paper names no version, and this is the only published one; it is identical to the draft.

**(1) Outcomes**

| Claim | Outcome |
|---|---|
| fig1ij-stroke-amplitude-asymmetry | partially reproduced: the upper wing's stroke falls in all 16 movies (−35°, p = 3e-5); the lower wing's rise (+6.6°) is not significant (p = 0.25) |
| fig1lm-wing-pitch-changes | reproduced |
| fig1n, fig1o, fig1pq (inhibition leaves the changes unchanged) | partially reproduced: no difference found, but b1 and b2 are not in the dataset |
| figs1-2-controller-gains-unchanged | partially reproduced: no difference, b1 and b2 missing; gains are close to Beatus et al. (2015) |
| fig2abc-i1-activation | reproduced |
| fig2def-i2-activation | partially reproduced: body pitch does not fall significantly |
| fig2ghi-b3-inhibition | reproduced, under the onset-to-40 ms body-pitch reading only |
| fig2s1-no-effect-other-manipulations | not reproduced: i2 inhibition raises stroke amplitude (+2.1°, corrected p = 0.025); no b3 activation files |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/43051b5b-9c24-4f4c-bee1-20c4e5e4219c/tool-results/bvlggy6di.txt"
}
```

```
1	I finished steps 1 to 6 of the Author section, ending with the handover. The entry checks with 0 errors and the notebook runs cleanly from a fresh environment in about 11 minutes. Nothing is committed.
2	
3	The dataset is pinned to version 0.260521.0237. The paper names no version, and this is the only published one; it is identical to the draft.
4	
5	**(1) Outcomes**
6	
7	| Claim | Outcome |
8	|---|---|
9	| fig1ij-stroke-amplitude-asymmetry | partially reproduced: the upper wing's stroke falls in all 16 movies (−35°, p = 3e-5); the lower wing's rise (+6.6°) is not significant (p = 0.25) |
10	| fig1lm-wing-pitch-changes | reproduced |
11	| fig1n, fig1o, fig1pq (inhibition leaves the changes unchanged) | partially reproduced: no difference found, but b1 and b2 are not in the dataset |
12	| figs1-2-controller-gains-unchanged | partially reproduced: no difference, b1 and b2 missing; gains are close to Beatus et al. (2015) |
13	| fig2abc-i1-activation | reproduced |
14	| fig2def-i2-activation | partially reproduced: body pitch does not fall significantly |
15	| fig2ghi-b3-inhibition | reproduced, under the onset-to-40 ms body-pitch reading only |
16	| fig2s1-no-effect-other-manipulations | not reproduced: i2 inhibition raises stroke amplitude (+2.1°, corrected p = 0.025); no b3 activation files |
17	| fig2jk-two-functional-groups | partially reproduced |
18	| fig3de, fig3f, fig3s2 | reproduced (fig3s2 only on the average wingbeats with the 5e-10 N·m rule) |
19	| fig3hj-stroke-amplitude-drives-z-torque | not reproduced: upper wing pitch gives z torque that is not "little" |
20	| fig4cf-i1-unilateral-torques | not reproduced: stroke gives more roll torque than wing pitch, the reverse of the claim |
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 75,140p claims/ludlow-2026.yaml; grep -n -A6 '^  - id:\|^- id:' claims/ludlow-2026.yaml | grep -v '^\-\-$' | grep -n 'id:\|statement\|source\|figure\|where' | head -80
```

```
#   (Figure 2 supplement 1), i1 inhibition 100, i2 inhibition 34, b3 activation 68; b1 and b2
#   activation 75 and 84 (Figure 2J, order assumed from the legend's list).
# - Roll perturbations with optogenetic silencing (Figure 1). Ferromagnetic pin on the notum; LED
#   (GtACR1) from t = 0 to 50 ms; magnetic pulse from t = 15 to 22 ms. Movies kept when the
#   perturbation is principally about roll. Pre-perturbation wingbeat the last before LED onset;
#   peak corrective wingbeat the one in t = 22 to 50 ms with the minimum upper-wing stroke
#   amplitude. Upper wing is the wing uppermost just after the perturbation (contralateral to the
#   roll). Genetic control SS01062 > UAS-GtACR1, N = 17 (Figure 1I). Figure 1N-Q N = 30, 50, 20,
#   30, 31 and 12 over six groups, Figure 1 supplement 2 N = 50, 20, 30, 31, 9 and 30; the order of
#   the groups is in the figure only, not read. None of the six Figure 1N counts is 17, so the
#   control group of Figures 1N-Q is not the 17 movies of Figure 1I; the text does not say how the
#   two sets of control movies differ.
# - Figure 2J lists one control (N = 195, the CsChrimson control of panel A) for all six groups,
#   b3 inhibition included, while panel G compares b3 inhibition with the GtACR1 control (N = 557).
#
# Details the paper leaves open that recur below.
# - O1, stroke amplitude per wingbeat. (a) maximum minus minimum stroke angle within the wingbeat
#   (back flip to back flip); (b) as in the code, the stroke-angle difference between successive
#   flips, averaged over the two half strokes of the wingbeat.
# - O2, peak wing pitch and wing pitch amplitude. Peak is the maximum of the wing pitch angle
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('claims/ludlow-2026.yaml'))
for c in d['claims']: print(c['id'],'|',c['statement'],'|',c['source'],'\n')
E
grep -n -i 'abstract' claims/ludlow-2026.yaml | head
```

```
fig1ij-stroke-amplitude-asymmetry | Across roll perturbations of genetic control flies, the upper wing's stroke amplitude decreases markedly from the pre-perturbation to the peak corrective wingbeat, and the lower wing's stroke amplitude increases by a smaller but significant amount. | Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 2; Figure 1I and 1J 

fig1lm-wing-pitch-changes | During roll correction in genetic controls the peak wing pitch angle of the upper wing decreases, consistently across perturbations, and the amplitude of the lower wing's pitch angle decreases slightly. | Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 2; Figure 1K, 1L and 1M 

fig1n-upper-stroke-unchanged-by-inhibition | Inhibiting any one of the i1, i2, b3, b1 or b2 motor neurons leaves the decrease in upper-wing stroke amplitude during roll correction similar to that of controls. | Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3; Figure 1N 

fig1o-lower-stroke-unchanged-by-inhibition | The distributions of lower-wing stroke amplitude changes during roll correction are similar across all inhibition conditions and controls. | Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3; Figure 1O 

fig1pq-wing-pitch-unchanged-by-inhibition | The change in peak wing pitch angle of both the upper and the lower wing during roll correction is comparable across inhibition conditions and consistent with genetic controls. | Results, Detailed wing kinematics during free-flight roll perturbations, paragraph 3; Figure 1P and 1Q 

figs1-2-controller-gains-unchanged | Fitting the proportional-integral roll controller of Beatus et al. (2015) to each perturbation, none of its parameters (integral gain, proportional gain, time delay) changes significantly across the motor-neuron inhibition conditions. | Results, Detailed wing kinematics during free-flight roll perturbations
[... 28 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/ludlow-2026-01.md",
 "content": "# ludlow-2026, Ludlow et al. 2026\n\nSeven claims reproduced on the dataset, nine partially and two not reproduced;\nthe two connectome claims of Figure 5, on the BANC electron-microscopy dataset\n(`data: elsewhere`), are counted apart and blocked as `not_runnable`, as the\npaper names no version and the data are served through CAVE and Codex, which\nneed an account and token this run did not have. Four outcomes rest on an\nassumption: `fig2ghi-b3-inhibition` on the onset-to-40 ms reading of body\npitch, `fig2s1-no-effect-other-manipulations` on counting the two stroke\namplitude definitions among the criterion's readings, `fig3s2-other-variables-small-torque`\non the average wingbeats with the 5e-10 N m threshold at the model's own scale\n(or the relative rule), and `fig4kp-stroke-increase-torques` on one\ncombination of readings (4.30 against a bound of 4.4). The first verification\nround agreed with all 20 outcomes, though it gave the Figure 5 block as\n`data_missing`, which the author did not take; in reply to its points the\nauthor ran the omnibus test with the code's stroke amplitude and changed\n`fig2s1-no-effect-other-manipulations` from not reproduced to partially\nreproduced. The second round agreed with that change and with all 20\noutcomes, and nothing was proposed after it, so there was no third round. It\npins version 0.260521.0237, the only published version. The paper, Ludlow,\nDhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson and Cohen, \"A\nmulti-muscular, redundant strategy for free-flight roll stability\" (eLife,\ndoi:10.7554/elife.112125), perturbs Drosophila in roll with a magnetic pulse\nwhile silencing the i1, i2 or b3 wing steering motor neuron with GtACR1 (b1\nand b2 from Whitehead et al. 2022), activates or inhibits these neurons in free\nflight, uses a quasi-steady aerodynamic model to ask which wing motions give\nroll and z torque, and groups the motor neurons by their haltere inputs in the\nBANC connectome. The claims were written from version 1 of the eLife reviewed\npreprint without its figures, Table 1, Table 2 or its equations; the controller\nfit, the quasi-steady model's constants and the sign conventions were read from\nthe lab's MATLAB repository that the Data availability statement links, which\nholds no data. In 16 control perturbation movies the upper wing's stroke\namplitude falls in all 16 (mean -35.3 degrees), but the lower wing's rise\n(+6.6 degrees, Wilcoxon p = 0.25) is not significant, nor at any wingbeat from\n22 to 40 ms (p 0.10 to 0.21), so `fig1ij-stroke-amplitude-asymmetry` is\npartial. The upper wing's peak pitch falls (mean -9.0 degrees, p = 0.044) with\npeak pitch read as the maximum of the deposited angle, which the claims file\nfixes; its extreme on the back-to-front sweep, where the Results place it,\ngives +2.2 degrees and no i1 activation effect. Inhibiting i1, i2 or b3 changes\nno roll correction kinematics and no controller parameter (smallest corrected p\n0.23), but the four inhibition claims are partial because b1 and b2 are not in\nthe dataset. i1 activation reproduces in full (stroke amplitude median -29.8\nagainst -1.4 degrees); i2 activation lowers stroke amplitude and peak wing\npitch, but body pitch does not fall (corrected p 0.28); b3 inhibition raises\nstroke amplitude and, from onset to 40 ms only, body pitch, and the GtACR1\ncontrol also pitches up (+2.3 degrees). i2 inhibition raises stroke amplitude\n(median +2.1 against -0.4 degrees, corrected p 0.025) under six of the eight\nstroke readings, and there are no b3 activation files. In the quasi-steady\nmodel on the average wingbeats, the stroke amplitude changes add little roll\ntorque and the upper wing pitch is the largest contributor (8.0 x 1e-10 N m),\nand the i2 unilateral torques reproduce; but the upper wing pitch also gives a\nz torque of 6.8 x 1e-10 N m, which is not little under either rule, and under\ni1 the stroke gives more roll torque than wing pitch (9.6 against 7.7), the\nreverse of the claim. The Methods' ellipse wing area gives a model that carries\n0.50 of the fly's weight, and the code's area 1.89. Round 1 found that\n`fig3s2-other-variables-small-torque`, `fig4kp-stroke-increase-torques` and\n`fig2ghi-b3-inhibition` each rest on one reading, that the shortened window\nmight explain the lower wing's result, that the wing pitch maximum falls on the\nfront-to-back sweep, that one movie (Expr_213) was classed as a perturbation\nmovie so that the counts match the paper's, and that the controller fit\nreturned a delay of 3.6 to 4.0 ms against a true 5 ms on synthetic input, a\nbias shared by all groups; in reply the per-wingbeat lower-wing test, the\nback-to-front check, the torques scaled to carry the weight, the movie-pair\nratios of Figure 4, the share of positive gains and Bonferroni over five were\nadded, the body-angle end point became the sample at 40 ms, three outcomes were\nmarked as resting on an assumption, leaving out Expr_213 changed nothing, and\nthe stroke convention became a new finding. Round 2 found sentences the outputs\ndid not support, among them a round-1 p-value, an unprinted comparison with\nBeatus et al. (2015), a circular sentence on the wing pitch reading and a\nsummary that listed two assumed outcomes of four, which were corrected. The\nauthor asked a reader no questions. The notebook ran in 654 s at first, 445 s\nof it streaming the files, with peak memory 0.42 GB, and 720 s at the end. The\nfirst full run failed with HTTP 403 when resolving the file download address,\nand the S3 address in each file's metadata was used instead; a bug in averaging\nwingbeats, in which the left and right stroke signs cancelled, was fixed during\ndevelopment before any outcome was written.\n\n69 recordings are deposited twice under two genotypes, so the 866 files hold\n797 distinct recordings, with the time base and all nine angle series\nidentical in every pair (critical): all 21 roll perturbation movies filed as i1\ninhibition are also filed as i2 inhibition, so i1 inhibition is not tested on\ndata of its own, and one perturbation movie (08042025/Expr_213) is filed under\nboth i2 and b3. All 47 i2 activation files are the same recordings as 47 files\nfiled as the CsChrimson genetic control (critical), and their data show the\nactivation phenotype (median stroke amplitude change -28.5 degrees, against\n-4.0 to +1.7 in every other control experiment); the attempt left them out of\nthe control and showed the other readings. Nothing in the files marks the\nmagnetic roll perturbation or the timing of its pulse, so the perturbation\nmovies were told apart by their body roll (median excursion 20 to 68 degrees\nper GtACR1 perturbation experiment, 2.0 to 8.7 in the others, apart from i1\nactivation experiment 16082019/Expr_45 at 20.9). The sign of the body roll\nangle is undocumented and opposite to the convention of the linked code\n(Spearman rho = -0.69 between the code's roll torque and the measured roll\nacceleration over 251 wingbeats), and so is the zero and direction of the\nstroke and wing pitch angles; with the code's convention the wing pitch maximum\nfalls on the front-to-back sweep in 1299 of 1333 wingbeats, where the paper\nplaces the peak on the back-to-front sweep (both major). The files hold 50 ms\nper movie, from 10 ms before to 40 ms after LED onset (73 end earlier), so the\nfour pre-stimulus wingbeats, the correction window to 50 ms and the view from\n-20 to 50 ms cannot be used as described; the MP4 videos hold 1810 to 2311\nframes (226 to 289 ms at 8000 frames/s), but the files give them 30 frames/s\nand a start of 0 s, so their frames cannot be tied to LED onset (major). The b3\nactivation flights (68 movies in the paper) are not in the dandiset, though the\npaper says all behavioral data collected for it are deposited there, nor are\nthe b1 and b2 data reused from Whitehead et al. (2022), and group counts differ\nfrom the legends: i1 activation 62 files against 119, i1 inhibition 28 against\n100, the GtACR1 control 167 against 557 or 345 and the CsChrimson control 310\nagainst 195 (major). The OptogeneticSeries holds 0.232 W at every sample from\n-10 to 40 ms with a rate of NaN, every file gives 625 nm, including the GtACR1\nfiles for which the paper used a 565 nm LED, the session descriptions give the\nstimulus as 0.05 ms, and the stimulus site's location is \"TBD\" (major). The\nCsChrimson control line is filed as SS010162 where the paper has SS01062, every\nstrain string doubles the UAS, one b3 experiment (Expr_97) is dated 29012014\namong neighbours dated March 2024, and the files hold no centre-of-mass\nposition (minor). In the paper, the Methods cite Figure 1 panels R to V where\nFigure 1 has panels A to Q, and Figure 2J gives the CsChrimson control (N = 195)\nfor b3 inhibition, which panel G compares with the GtACR1 control (N = 557, or\n345 in the supplement). Questions are put to the paper's authors on the stroke\namplitude definition, how the Kruskal-Wallis test with Bonferroni correction\nwas applied and to which control movies, the time point of the Figure 2 body\nangles, the representative movies of Figures 3 and 4 and whether body motion\nentered the torques, the wing area, and whether peak wing pitch is the maximum\nof the deposited angle.\n\nThe author's points on the protocol: step 1.3 compares the pinned version with\nthe newest published one, which does not fit a dataset with one published\nversion; step 2 does not say what to do when a sign convention can only be\nestablished through a model, and the code's geometry was set against the\nmeasured kinematics and recorded as a finding; there is no rule for duplicates\nwhen the data show which copy is right, and the phenotype was followed for the\ni2 activation movies while every assignment was run for the inhibition\nduplicates; `data: elsewhere` does not cover a public dataset that needs\naccount credentials and has no version, and those claims were blocked as\n`not_runnable`; and `tools/entry.py handover` needs `nbformat`, which is not\ninstalled by default, so it was run through `uv run --with nbformat`.\n"
}
```

```
File created successfully at: docs/pilot-notes/ludlow-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/ludlow-2026-01.md",
 "old_string": "added, the body-angle end point became the sample at 40 ms, three outcomes were",
 "new_string": "added, the body-angle end point became the sample at 40 ms, four outcomes were"
}
```

```
The file docs/pilot-notes/ludlow-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/ludlow-2026-01.md",
 "old_string": "the session descriptions give the\nstimulus as 0.05 ms, and",
 "new_string": "the session descriptions give the\nstimulus as \"from 0.0ms to 0.05ms\", 50 ms written in seconds with a\nmillisecond unit, and"
}
```

```
The file docs/pilot-notes/ludlow-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

Now the summary.

**Agent calls Write**

```json
{
 "file_path": "summaries/ludlow-2026-01.md",
 "content": "The paper's account of roll correction held up in part in this data. In control flies the upper wing's stroke amplitude and peak pitch fell as reported, but the lower wing's stroke increase was not significant, and inhibiting i1, i2 or b3 left correction unchanged, though b1 and b2 are not in the dataset. Activating i1 or i2 cut stroke amplitude and inhibiting b3 raised it, but i2 activation did not pitch flies down. In the aerodynamic model upper wing pitch drove the corrective roll torque, but it also gave sizable z torque, and under i1 the stroke outweighed pitch for roll. The connectome clustering could not be tested, as the BANC data need an account and the paper names no version.\n"
}
```

```
File created successfully at: summaries/ludlow-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/ludlow-2026-01.md; grep -c . docs/pilot-notes/ludlow-2026-01.md; grep -n -i 'rather\|—\|\*\*' docs/pilot-notes/ludlow-2026-01.md summaries/ludlow-2026-01.md; git status --short
```

```
122 summaries/ludlow-2026-01.md
133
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
?? docs/pilot-notes/ludlow-2026-01.md
?? scripts
?? summaries/ludlow-2026-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/ludlow-2026-01.md",
 "content": "The paper's account of roll correction held up in part in this data. In control flies the upper wing's stroke amplitude and peak pitch fell, but the lower wing's stroke increase was not significant, and inhibiting i1, i2 or b3 left correction unchanged, though b1 and b2 are not in the dataset. Activating i1 or i2 cut stroke amplitude and inhibiting b3 raised it, but i2 activation did not pitch flies down. In the aerodynamic model upper wing pitch drove the corrective roll torque, but it also gave sizable z torque, and under i1 the stroke outweighed pitch for roll. The connectome clustering was not tested, as the BANC data need an account and have no named version.\n"
}
```

```
The file summaries/ludlow-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/ludlow-2026-01.md
```

```
118 summaries/ludlow-2026-01.md
```

**Agent calls Read**

```json
{
 "file_path": "docs/pilot-notes/ludlow-2026-01.md"
}
```

```
1	# ludlow-2026, Ludlow et al. 2026
2	
3	Seven claims reproduced on the dataset, nine partially and two not reproduced;
4	the two connectome claims of Figure 5, on the BANC electron-microscopy dataset
5	(`data: elsewhere`), are counted apart and blocked as `not_runnable`, as the
6	paper names no version and the data are served through CAVE and Codex, which
7	need an account and token this run did not have. Four outcomes rest on an
8	assumption: `fig2ghi-b3-inhibition` on the onset-to-40 ms reading of body
9	pitch, `fig2s1-no-effect-other-manipulations` on counting the two stroke
10	amplitude definitions among the criterion's readings, `fig3s2-other-variables-small-torque`
11	on the average wingbeats with the 5e-10 N m threshold at the model's own scale
12	(or the relative rule), and `fig4kp-stroke-increase-torques` on one
13	combination of readings (4.30 against a bound of 4.4). The first verification
14	round agreed with all 20 outcomes, though it gave the Figure 5 block as
15	`data_missing`, which the author did not take; in reply to its points the
16	author ran the omnibus test with the code's stroke amplitude and changed
17	`fig2s1-no-effect-other-manipulations` from not reproduced to partially
18	reproduced. The second round agreed with that change and with all 20
19	outcomes, and nothing was proposed after it, so there was no third round. It
20	pins version 0.260521.0237, the only published version. The paper, Ludlow,
[... 117 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/ludlow-2026-01.md",
 "old_string": "acceleration over 251 wingbeats), and so is the zero and direction of the\nstroke and wing pitch angles; with the code's convention the wing pitch maximum",
 "new_string": "acceleration over 251 wingbeats), and the zero and direction of the stroke and\nwing pitch angles are undocumented too; with the code's convention the wing pitch maximum"
}
```

```
The file docs/pilot-notes/ludlow-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files and changed nothing else. The notes are in `docs/pilot-notes/ludlow-2026-01.md` and the summary in `summaries/ludlow-2026-01.md`, at 118 words. Nothing is committed. `git status` also shows some untracked dotfiles (`.bashrc`, `.idea`, `scripts` and others) that I did not create, and I left them as they are.

# ludlow-2026, Ludlow et al. 2026

Seven claims reproduced on the dataset, nine partially and two not reproduced; the two connectome claims of Figure 5, on the BANC electron-microscopy dataset (`data: elsewhere`), are counted apart and blocked as `not_runnable`, as the paper names no version and the data are served through CAVE and Codex, which need an account and token this run did not have. Four outcomes rest on an assumption: `fig2ghi-b3-inhibition` on the onset-to-40 ms reading of body pitch, `fig2s1-no-effect-other-manipulations` on counting the two stroke amplitude definitions among the criterion's readings, `fig3s2-other-variables-small-torque` on the average wingbeats with the 5e-10 N m threshold at the model's own scale (or the relative rule), and `fig4kp-stroke-increase-torques` on one combination of readings (4.30 against a bound of 4.4). The first verification round agreed with all 20 outcomes, though it gave the Figure 5 block as `data_missing`, which the author did not take; in reply to its points the author ran the omnibus test with the code's stroke amplitude and changed `fig2s1-no-effect-other-manipulations` from not reproduced to partially reproduced. The second round agreed with that change and with all 20 outcomes, and nothing was proposed after it, so there was no third round. It pins version 0.260521.0237, the only published version. The paper, Ludlow, Dhawan, Whitehead, Teoh, Ehrhardt, Cowan, Dickerson and Cohen, "A multi-muscular, redundant strategy for free-flight roll stability" (eLife, doi:10.7554/elife.112125), perturbs Drosophila in roll with a magnetic pulse while silencing the i1, i2 or b3 wing steering motor neuron with GtACR1 (b1 and b2 from Whitehead et al. 2022), activates or inhibits these neurons in free flight, uses a quasi-steady aerodynamic model to ask which wing motions give roll and z torque, and groups the motor neurons by their haltere inputs in the BANC connectome. The claims were written from version 1 of the eLife reviewed preprint without its figures, Table 1, Table 2 or its equations; the controller fit, the quasi-steady model's constants and the sign conventions were read from the lab's MATLAB repository that the Data availability statement links, which holds no data. In 16 control perturbation movies the upper wing's stroke amplitude falls in all 16 (mean -35.3 degrees), but the lower wing's rise (+6.6 degrees, Wilcoxon p = 0.25) is not significant, nor at any wingbeat from 22 to 40 ms (p 0.10 to 0.21), so `fig1ij-stroke-amplitude-asymmetry` is partial. The upper wing's peak pitch falls (mean -9.0 degrees, p = 0.044) with peak pitch read as the maximum of the deposited angle, which the claims file fixes; its extreme on the back-to-front sweep, where the Results place it, gives +2.2 degrees and no i1 activation effect. Inhibiting i1, i2 or b3 changes no roll correction kinematics and no controller parameter (smallest corrected p 0.23), but the four inhibition claims are partial because b1 and b2 are not in the dataset. i1 activation reproduces in full (stroke amplitude median -29.8 against -1.4 degrees); i2 activation lowers stroke amplitude and peak wing pitch, but body pitch does not fall (corrected p 0.28); b3 inhibition raises stroke amplitude and, from onset to 40 ms only, body pitch, and the GtACR1 control also pitches up (+2.3 degrees). i2 inhibition raises stroke amplitude (median +2.1 against -0.4 degrees, corrected p 0.025) under six of the eight stroke readings, and there are no b3 activation files. In the quasi-steady model on the average wingbeats, the stroke amplitude changes add little roll torque and the upper wing pitch is the largest contributor (8.0 x 1e-10 N m), and the i2 unilateral torques reproduce; but the upper wing pitch also gives a z torque of 6.8 x 1e-10 N m, which is not little under either rule, and under i1 the stroke gives more roll torque than wing pitch (9.6 against 7.7), the reverse of the claim. The Methods' ellipse wing area gives a model that carries 0.50 of the fly's weight, and the code's area 1.89. Round 1 found that `fig3s2-other-variables-small-torque`, `fig4kp-stroke-increase-torques` and `fig2ghi-b3-inhibition` each rest on one reading, that the shortened window might explain the lower wing's result, that the wing pitch maximum falls on the front-to-back sweep, that one movie (Expr_213) was classed as a perturbation movie so that the counts match the paper's, and that the controller fit returned a delay of 3.6 to 4.0 ms against a true 5 ms on synthetic input, a bias shared by all groups; in reply the per-wingbeat lower-wing test, the back-to-front check, the torques scaled to carry the weight, the movie-pair ratios of Figure 4, the share of positive gains and Bonferroni over five were added, the body-angle end point became the sample at 40 ms, four outcomes were marked as resting on an assumption, leaving out Expr_213 changed nothing, and the stroke convention became a new finding. Round 2 found sentences the outputs did not support, among them a round-1 p-value, an unprinted comparison with Beatus et al. (2015), a circular sentence on the wing pitch reading and a summary that listed two assumed outcomes of four, which were corrected. The author asked a reader no questions. The notebook ran in 654 s at first, 445 s of it streaming the files, with peak memory 0.42 GB, and 720 s at the end. The first full run failed with HTTP 403 when resolving the file download address, and the S3 address in each file's metadata was used instead; a bug in averaging wingbeats, in which the left and right stroke signs cancelled, was fixed during development before any outcome was written.

69 recordings are deposited twice under two genotypes, so the 866 files hold 797 distinct recordings, with the time base and all nine angle series identical in every pair (critical): all 21 roll perturbation movies filed as i1 inhibition are also filed as i2 inhibition, so i1 inhibition is not tested on data of its own, and one perturbation movie (08042025/Expr_213) is filed under both i2 and b3. All 47 i2 activation files are the same recordings as 47 files filed as the CsChrimson genetic control (critical), and their data show the activation phenotype (median stroke amplitude change -28.5 degrees, against -4.0 to +1.7 in every other control experiment); the attempt left them out of the control and showed the other readings. Nothing in the files marks the magnetic roll perturbation or the timing of its pulse, so the perturbation movies were told apart by their body roll (median excursion 20 to 68 degrees per GtACR1 perturbation experiment, 2.0 to 8.7 in the others, apart from i1 activation experiment 16082019/Expr_45 at 20.9). The sign of the body roll angle is undocumented and opposite to the convention of the linked code (Spearman rho = -0.69 between the code's roll torque and the measured roll acceleration over 251 wingbeats), and the zero and direction of the stroke and wing pitch angles are undocumented too; with the code's convention the wing pitch maximum falls on the front-to-back sweep in 1299 of 1333 wingbeats, where the paper places the peak on the back-to-front sweep (both major). The files hold 50 ms per movie, from 10 ms before to 40 ms after LED onset (73 end earlier), so the four pre-stimulus wingbeats, the correction window to 50 ms and the view from -20 to 50 ms cannot be used as described; the MP4 videos hold 1810 to 2311 frames (226 to 289 ms at 8000 frames/s), but the files give them 30 frames/s and a start of 0 s, so their frames cannot be tied to LED onset (major). The b3 activation flights (68 movies in the paper) are not in the dandiset, though the paper says all behavioral data collected for it are deposited there, nor are the b1 and b2 data reused from Whitehead et al. (2022), and group counts differ from the legends: i1 activation 62 files against 119, i1 inhibition 28 against 100, the GtACR1 control 167 against 557 or 345 and the CsChrimson control 310 against 195 (major). The OptogeneticSeries holds 0.232 W at every sample from -10 to 40 ms with a rate of NaN, every file gives 625 nm, including the GtACR1 files for which the paper used a 565 nm LED, the session descriptions give the stimulus as "from 0.0ms to 0.05ms", 50 ms written in seconds with a millisecond unit, and the stimulus site's location is "TBD" (major). The CsChrimson control line is filed as SS010162 where the paper has SS01062, every strain string doubles the UAS, one b3 experiment (Expr_97) is dated 29012014 among neighbours dated March 2024, and the files hold no centre-of-mass position (minor). In the paper, the Methods cite Figure 1 panels R to V where Figure 1 has panels A to Q, and Figure 2J gives the CsChrimson control (N = 195) for b3 inhibition, which panel G compares with the GtACR1 control (N = 557, or 345 in the supplement). Questions are put to the paper's authors on the stroke amplitude definition, how the Kruskal-Wallis test with Bonferroni correction was applied and to which control movies, the time point of the Figure 2 body angles, the representative movies of Figures 3 and 4 and whether body motion entered the torques, the wing area, and whether peak wing pitch is the maximum of the deposited angle.

The author's points on the protocol: step 1.3 compares the pinned version with the newest published one, which does not fit a dataset with one published version; step 2 does not say what to do when a sign convention can only be established through a model, and the code's geometry was set against the measured kinematics and recorded as a finding; there is no rule for duplicates when the data show which copy is right, and the phenotype was followed for the i2 activation movies while every assignment was run for the inhibition duplicates; `data: elsewhere` does not cover a public dataset that needs account credentials and has no version, and those claims were blocked as `not_runnable`; and `tools/entry.py handover` needs `nbformat`, which is not installed by default, so it was run through `uv run --with nbformat`.

---

The paper's account of roll correction held up in part in this data. In control flies the upper wing's stroke amplitude and peak pitch fell, but the lower wing's stroke increase was not significant, and inhibiting i1, i2 or b3 left correction unchanged, though b1 and b2 are not in the dataset. Activating i1 or i2 cut stroke amplitude and inhibiting b3 raised it, but i2 activation did not pitch flies down. In the aerodynamic model upper wing pitch drove the corrective roll torque, but it also gave sizable z torque, and under i1 the stroke outweighed pitch for roll. The connectome clustering was not tested, as the BANC data need an account and have no named version.

## End of run

22 turns, 2 minutes, $1.29 at API prices, result: success.
